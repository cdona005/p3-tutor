"""The tutor's guard: a PreToolUse hook that keeps the answer keys away from the main conversation.

tutor/.claude/settings.json registers it for Read, Grep, Glob, Bash and PowerShell. Claude Code
sends the tool call as JSON on stdin: tool_name, tool_input, cwd, and, only inside a subagent,
agent_type (the subagent's name) and agent_id. Exit 0 lets the call run; exit 2 blocks it, and the
model reads the one line printed on stderr. Anything this script cannot understand is blocked
(fail closed), and settings.json also sets "onFailure": "block", so a crash blocks too.

What is a key: any folder named "keys", wherever it sits (keys/, drafts/keys/, an absolute path),
because a draft key is as good as a key. Who may read them: only the subagents in ALLOWED_AGENTS.
Each agent allowed is one more place a key could leak from, so the list holds only the agent that
needs the key to do its job: the grader, which compares a submission with the key. The quiz skill
writes keys (Write is not guarded: writing reveals nothing), and its reviewer is not allowed.

What it blocks in the main conversation:

- Read: a file under a keys folder.
- Glob: a pattern or path that names a keys folder, or whose directory part, with a wildcard, could
  match one (k*/*, ?eys/*). A pattern such as **/*.json lists names only, so it is allowed.
- Grep: a path under a keys folder; a search of a folder that holds a keys folder anywhere below it
  (Grep prints matching lines, key content included), unless the glob filter cannot match any key
  file there. A search of lessons/ or of one file is allowed; a search with no path searches the
  workspace root, which holds keys/, so it is blocked.
- Bash and PowerShell: the word "keys" in the command, also with quotes or backslashes taken out
  (k""eys); a wildcard or brace word that expands to a keys folder (*/0001.json, k*/*, {k,x}eys);
  a recursive search (grep -r, rg, ag, ack, git grep), a find that runs commands or feeds a loop,
  or a copy or archive (cp, mv, tar, zip, rsync) over a folder that holds a keys folder below it;
  eval, base64 and $'..' quoting; and inline code in an interpreter (python -c, perl -e, node -e).

Known gaps, accepted: a name assembled from shell variables (a=ke; cat ${a}ys/x), through a script
file the model wrote itself, or on a tool this hook is not registered for, gets past. The guard
stops direct and accidental reads and the obvious detours; it is a second line behind the tutor's
instructions, not a proof. Symlinks are resolved for the file tools only.
"""

from __future__ import annotations

import fnmatch
import glob
import itertools
import json
import os
import posixpath
import re
import shlex
import sys

# the subagents that may read a key; each name is the subagent's `name` in its frontmatter
ALLOWED_AGENTS = {"grader"}
# the folder name that marks a key
KEYS = "keys"
# a folder search stops being trusted past this many folders, and is blocked
WALK_LIMIT = 20000

MESSAGE = (
    "The answer keys (keys/) are closed to the main conversation; only the grader subagent reads "
    "them. Do not read, search or list a key. To grade answers, start the grader; to help the "
    "learner, work from the lessons and the learner's own reasoning."
)


class Blocked(Exception):
    """A tool call that reaches a key; the message says why, for the log."""


def slashes(text: str) -> str:
    """The text with Windows backslashes turned into forward slashes, so one rule fits both."""
    return text.replace("\\", "/")


def absolute(path: str, cwd: str) -> str:
    """A path made absolute against cwd, normalized, with ~ expanded and slashes forward."""
    p = slashes(os.path.expanduser(path))
    if not (p.startswith("/") or re.match(r"^[A-Za-z]:/", p)):
        p = posixpath.join(slashes(cwd), p)
    return posixpath.normpath(p)


def has_keys_part(path: str) -> bool:
    """True when any folder or file name along the path is "keys", in any letter case."""
    return any(part.lower() == KEYS for part in slashes(path).split("/"))


def in_keys(path: str, cwd: str) -> bool:
    """True when the path, or the real file a symlink on it points to, lies under a keys folder."""
    if not path:
        return False
    full = absolute(path, cwd)
    if has_keys_part(full):
        return True
    try:
        return has_keys_part(os.path.realpath(full))
    except (OSError, ValueError):
        return True  # a path that cannot be resolved is not trusted


def tree_has_keys(directory: str, cwd: str) -> bool:
    """True when the folder is, holds below it, or is inside a keys folder; too large a tree counts."""
    full = absolute(directory, cwd)
    if in_keys(full, cwd):
        return True
    if not os.path.isdir(full):
        return False
    seen = 0
    for root, dirs, _files in os.walk(full):
        dirs[:] = [d for d in dirs if d != ".git"]
        if any(d.lower() == KEYS for d in dirs):
            return True
        seen += len(dirs)
        if seen > WALK_LIMIT:
            return True
    return False


def key_files_under(directory: str, cwd: str) -> list[str]:
    """The file names inside every keys folder at or below the directory, for filter checks."""
    full = absolute(directory, cwd)
    names: list[str] = []
    for root, dirs, files in os.walk(full):
        dirs[:] = [d for d in dirs if d != ".git"]
        if has_keys_part(slashes(root)):
            names.extend(files)
    return names


def check_read(tool_input: dict, cwd: str) -> None:
    """Read: block a file under a keys folder."""
    target = tool_input.get("file_path") or tool_input.get("path") or ""
    if in_keys(target, cwd):
        raise Blocked(f"Read of {target}")


def check_glob(tool_input: dict, cwd: str) -> None:
    """Glob: block a pattern or path that names a keys folder or could wildcard-match its name."""
    base = tool_input.get("path") or cwd
    if in_keys(base, cwd):
        raise Blocked(f"Glob in {base}")
    pattern = slashes(tool_input.get("pattern") or "")
    parts = [p for p in pattern.split("/") if p]
    for i, part in enumerate(parts):
        if part == "**":
            continue
        is_dir_part = i < len(parts) - 1
        if part.lower() == KEYS or (is_dir_part and fnmatch.fnmatch(KEYS, part.lower())):
            raise Blocked(f"Glob pattern {pattern}")
    if in_keys(pattern, base):
        raise Blocked(f"Glob pattern {pattern}")


def check_grep(tool_input: dict, cwd: str) -> None:
    """Grep: block a path in a keys folder and a folder search that could print key lines."""
    target = tool_input.get("path") or cwd
    if in_keys(target, cwd):
        raise Blocked(f"Grep of {target}")
    full = absolute(target, cwd)
    if os.path.isdir(full) and tree_has_keys(full, cwd):
        pattern = tool_input.get("glob")
        if pattern:
            # a glob filter that cannot match any key file there keeps the search off the keys
            names = key_files_under(full, cwd)
            wanted = slashes(pattern).split("/")[-1]
            if not any(fnmatch.fnmatch(n, wanted) for n in names):
                return
        raise Blocked(f"Grep of the folder {target}, which holds a keys folder")


def brace_expand(word: str) -> list[str]:
    """The words a shell would make from one {a,b} group at a time, up to a small cap."""
    match = re.search(r"\{([^{}]*,[^{}]*)\}", word)
    if not match or word.count("{") > 6:
        return [word]
    head, tail = word[: match.start()], word[match.end():]
    out: list[str] = []
    for choice in match.group(1).split(","):
        out.extend(brace_expand(head + choice + tail))
        if len(out) > 200:
            break
    return out


def shell_words(command: str) -> list[str]:
    """The words of a shell command, split like a shell, or on whitespace when quoting is broken."""
    try:
        lexer = shlex.shlex(command, posix=True, punctuation_chars=True)
        lexer.whitespace_split = True
        return list(lexer)
    except ValueError:
        return command.split()


def check_shell(command: str, cwd: str) -> None:
    """Bash and PowerShell: block every way the rules in the docstring name."""
    flat = slashes(command)
    stripped = re.sub(r"[\\'\"`]", "", command)
    for variant in (flat, stripped):
        if re.search(r"(?<![A-Za-z0-9_.])keys(?![A-Za-z0-9_])", variant, re.I):
            raise Blocked("the word keys in a shell command")
    if re.search(r"\beval\b|\bbase64\b|\$'", command):
        raise Blocked("eval, base64 or $'..' quoting")
    if re.search(r"\b(python[0-9.]*|py)\s+(-[A-Za-z]*c\b|-c)|\b(perl|ruby)\s+-[A-Za-z]*e\b|"
                 r"\bnode\s+(-e|--eval)\b|\bphp\s+-r\b|\bpowershell\b.*-[Ee]nc", command):
        raise Blocked("inline code in an interpreter")

    words = shell_words(command)
    # wildcard and brace words that expand to a keys folder: */0001.json, k*/*, {k,x}eys
    for word in words:
        for candidate in brace_expand(word):
            if candidate != word and has_keys_part(slashes(candidate)):
                raise Blocked(f"a brace word that expands to keys: {word}")
            if any(c in candidate for c in "*?["):
                pattern = absolute(candidate, cwd)
                for hit in itertools.islice(glob.iglob(pattern, recursive=True), 5000):
                    if has_keys_part(hit):
                        raise Blocked(f"a wildcard that expands to keys: {word}")

    dirs = [w for w in words if not w.startswith("-") and os.path.isdir(absolute(w, cwd))]
    searcher = re.search(r"\b(rg|ag|ack)\b", command) or re.search(
        r"\b(grep|egrep|fgrep)\b.*\s(-[A-Za-z]*[rR][A-Za-z]*|--recursive|--dereference-recursive)\b", command
    ) or re.search(r"\bgit\s+grep\b", command)
    runner = re.search(r"\bfind\b", command) and re.search(
        r"-exec|-execdir|-ok|-okdir|xargs|\$\(|`|\bwhile\b|\bfor\b", command
    )
    copier = re.search(r"\b(cp|mv|tar|zip|rsync|ln|install|7z)\b", command)
    if searcher or runner or copier or re.search(r"\bxargs\b", command):
        for directory in dirs or [cwd]:
            if tree_has_keys(directory, cwd):
                raise Blocked(f"a search, run or copy over {directory}, which holds a keys folder")


def decide(event: dict) -> None:
    """Raise Blocked when this tool call may not run; return when it may."""
    agent = event.get("agent_type")
    if isinstance(agent, str) and agent in ALLOWED_AGENTS:
        return
    cwd = event.get("cwd") or os.getcwd()
    tool = event.get("tool_name")
    tool_input = event.get("tool_input")
    if not isinstance(tool_input, dict):
        raise Blocked("a tool call whose input could not be read")
    if tool == "Read":
        check_read(tool_input, cwd)
    elif tool == "Glob":
        check_glob(tool_input, cwd)
    elif tool == "Grep":
        check_grep(tool_input, cwd)
    elif tool in ("Bash", "PowerShell"):
        check_shell(str(tool_input.get("command") or ""), cwd)


def main() -> int:
    """Read the hook input from stdin; exit 0 to allow the call and 2, with a message, to block it."""
    try:
        event = json.loads(sys.stdin.read())
        if not isinstance(event, dict):
            raise ValueError("the hook input is not an object")
        decide(event)
    except Blocked as why:
        print(f"{MESSAGE} (blocked: {why})", file=sys.stderr)
        return 2
    except Exception as why:  # fail closed: a guard that cannot decide does not let the call through
        print(f"{MESSAGE} (the keys guard could not read this call: {why})", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

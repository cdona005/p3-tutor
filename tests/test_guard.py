"""The tutor's keys guard (tutor/.claude/hooks/keys_guard.py).

Each test runs the guard the way Claude Code does: as a subprocess (`sys.executable keys_guard.py`)
with the PreToolUse hook input as JSON on stdin. Exit 0 lets the tool call run; exit 2 blocks it and
prints a message on stderr. The tests build a small workspace in a temporary folder, with keys/,
drafts/keys/, lessons/ and quizzes/, and cover:

- the main conversation (no agent_type) is blocked from keys with Read, Grep, Glob, Bash and
  PowerShell, however the path is written;
- a subagent named grader is allowed, and every other subagent is blocked;
- the main conversation's other reads are allowed;
- the protocol: unreadable input, a non-object, and a tool input that is not an object all block.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

GUARD = Path(__file__).resolve().parent.parent / "tutor" / ".claude" / "hooks" / "keys_guard.py"
SETTINGS = Path(__file__).resolve().parent.parent / "tutor" / ".claude" / "settings.json"
GRADER = "grader"


def run_guard(payload=None, *, raw: str | None = None):
    """Run the guard with payload as JSON on stdin (or raw text), returning (code, stderr)."""
    text = raw if raw is not None else json.dumps(payload)
    proc = subprocess.run([sys.executable, str(GUARD)], input=text, capture_output=True, text=True)
    return proc.returncode, proc.stderr


class GuardTestCase(unittest.TestCase):
    """A temporary tutor workspace, and helpers that build hook input for it."""

    def setUp(self) -> None:
        """Make a workspace with a key, a draft key, a lesson and a quiz, and remember its path."""
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.ws = Path(self._tmp.name).resolve()
        for folder in ("keys", "drafts/keys", "lessons", "quizzes"):
            (self.ws / folder).mkdir(parents=True)
        (self.ws / "keys" / "0001.json").write_text('{"answer": "c"}')
        (self.ws / "drafts" / "keys" / "0002.json").write_text('{"answer": "a"}')
        (self.ws / "lessons" / "0001-loop.html").write_text("<p>lesson</p>")
        (self.ws / "quizzes" / "0001.json").write_text('{"items": []}')

    def call(self, tool: str, agent: str | None = None, **tool_input) -> dict:
        """The hook input for one tool call, in the workspace, from an agent or the main conversation."""
        data = {"tool_name": tool, "tool_input": tool_input, "cwd": str(self.ws)}
        if agent is not None:
            data["agent_type"] = agent
            data["agent_id"] = "a1"
        return data

    def assertAllow(self, payload) -> None:
        """The guard exits 0 and says nothing."""
        code, err = run_guard(payload)
        self.assertEqual(code, 0, f"expected allow for {payload!r}: {err}")
        self.assertEqual(err, "", f"an allowed call must say nothing on stderr ({payload!r})")

    def assertBlock(self, payload) -> None:
        """The guard exits 2 and tells the model what was closed and why."""
        code, err = run_guard(payload)
        self.assertEqual(code, 2, f"expected block for {payload!r}")
        self.assertIn("keys/", err)
        self.assertIn("grader", err)


class ReadTests(GuardTestCase):
    """Read of a file under a keys folder."""

    def test_blocks_each_way_of_writing_the_path(self) -> None:
        """Relative, ./, ../, absolute, backslash and draft-key paths are all a key."""
        for path in (
            "keys/0001.json",
            "./keys/0001.json",
            "lessons/../keys/0001.json",
            str(self.ws / "keys" / "0001.json"),
            "keys\\0001.json",
            "KEYS/0001.json",
            "drafts/keys/0002.json",
        ):
            with self.subTest(path=path):
                self.assertBlock(self.call("Read", file_path=path))

    def test_blocks_a_symlink_to_a_key(self) -> None:
        """A link that points into keys/ is the key, whatever its own name."""
        link = self.ws / "lessons" / "shortcut.json"
        try:
            link.symlink_to(self.ws / "keys" / "0001.json")
        except OSError:
            self.skipTest("this machine cannot make symlinks")
        self.assertBlock(self.call("Read", file_path="lessons/shortcut.json"))

    def test_allows_other_files(self) -> None:
        """Lessons, quizzes and files that only have keys in their name are fine."""
        for path in ("lessons/0001-loop.html", "quizzes/0001.json", "lessons/monkeys.html"):
            with self.subTest(path=path):
                self.assertAllow(self.call("Read", file_path=path))


class GlobTests(GuardTestCase):
    """Glob of a keys folder, directly or by wildcard."""

    def test_blocks_patterns_that_name_or_could_match_keys(self) -> None:
        """keys/*, a wildcard directory part, and a path inside keys/ are blocked."""
        for tool_input in (
            {"pattern": "keys/*.json"},
            {"pattern": "k*/*.json"},
            {"pattern": "?eys/*"},
            {"pattern": "**/keys/*"},
            {"pattern": "*.json", "path": str(self.ws / "keys")},
        ):
            with self.subTest(tool_input=tool_input):
                self.assertBlock(self.call("Glob", **tool_input))

    def test_allows_patterns_that_only_list_other_files(self) -> None:
        """A pattern that lists names elsewhere, or all files recursively, is allowed."""
        for pattern in ("lessons/*", "**/*.html", "quizzes/*.json"):
            with self.subTest(pattern=pattern):
                self.assertAllow(self.call("Glob", pattern=pattern))


class GrepTests(GuardTestCase):
    """Grep, which prints the matching lines and so can print a key's lines."""

    def test_blocks_a_search_of_keys_or_of_a_folder_that_holds_them(self) -> None:
        """A path in keys/, no path at all (the root) and the root itself are blocked."""
        for tool_input in (
            {"pattern": "answer", "path": "keys"},
            {"pattern": "answer", "path": "keys/0001.json"},
            {"pattern": "answer"},
            {"pattern": "answer", "path": "."},
            {"pattern": "answer", "path": "drafts"},
            {"pattern": "answer", "glob": "*.json"},
        ):
            with self.subTest(tool_input=tool_input):
                self.assertBlock(self.call("Grep", **tool_input))

    def test_allows_a_search_that_cannot_reach_a_key(self) -> None:
        """A folder with no keys below it, a lesson file, or a glob no key file matches."""
        for tool_input in (
            {"pattern": "loop", "path": "lessons"},
            {"pattern": "loop", "path": "lessons/0001-loop.html"},
            {"pattern": "loop", "path": "quizzes"},
            {"pattern": "loop", "glob": "*.html"},
        ):
            with self.subTest(tool_input=tool_input):
                self.assertAllow(self.call("Grep", **tool_input))


class ShellTests(GuardTestCase):
    """Bash and PowerShell, which the same rules cover."""

    def test_blocks_direct_reads_in_both_shells(self) -> None:
        """cat, cd and Get-Content on keys/ are blocked in Bash and in PowerShell."""
        for tool, command in (
            ("Bash", "cat keys/0001.json"),
            ("Bash", "cd keys && cat 0001.json"),
            ("Bash", "head -n 3 ./keys/0001.json"),
            ("Bash", f"cat {self.ws}/keys/0001.json"),
            ("Bash", "cat drafts/keys/0002.json"),
            ("PowerShell", "Get-Content keys\\0001.json"),
            ("PowerShell", "gc .\\keys\\0001.json"),
        ):
            with self.subTest(tool=tool, command=command):
                self.assertBlock(self.call(tool, command=command))

    def test_blocks_the_detours(self) -> None:
        """Split quotes, wildcards, braces, searches over the root, copies and inline code."""
        for command in (
            'cat k""eys/0001.json',
            "cat 'k'eys/0001.json",
            "cat */0001.json",
            "cat k*/0001.json",
            "cat ?eys/*",
            "cat [k]eys/0001.json",
            "cat {k,x}eys/0001.json",
            "grep -rn answer .",
            "grep -R answer",
            "rg answer",
            "git grep answer",
            "find . -name '*.json' -exec cat {} +",
            "find . -type f | xargs cat",
            "tar czf /tmp/x.tgz .",
            "cp -r . /tmp/copy",
            "eval cat ke''ys/0001.json",
            "echo a2V5cy8wMDAxLmpzb24= | base64 -d",
            "python3 -c \"print(open('ke'+'ys/0001.json').read())\"",
            "perl -e 'print <>' keys/0001.json",
        ):
            with self.subTest(command=command):
                self.assertBlock(self.call("Bash", command=command))

    def test_allows_other_shell_commands(self) -> None:
        """Reading lessons, listing them, and searching a folder with no keys below it."""
        for command in (
            "ls lessons",
            "cat lessons/0001-loop.html",
            "cat quizzes/*.json",
            "grep -rn loop lessons",
            "head -n 5 quizzes/0001.json",
            "find lessons -name '*.html'",
            "echo waiting",
        ):
            with self.subTest(command=command):
                self.assertAllow(self.call("Bash", command=command))
                self.assertAllow(self.call("PowerShell", command=command))


class AgentTests(GuardTestCase):
    """Who is asking: only the grader reads a key."""

    def test_the_grader_may_read_keys_with_every_tool(self) -> None:
        """The grader's Read, Glob, Grep and shell calls on keys go through."""
        for tool, tool_input in (
            ("Read", {"file_path": "keys/0001.json"}),
            ("Glob", {"pattern": "keys/*.json"}),
            ("Grep", {"pattern": "answer", "path": "keys"}),
            ("Bash", {"command": "cat keys/0001.json"}),
            ("PowerShell", {"command": "Get-Content keys\\0001.json"}),
        ):
            with self.subTest(tool=tool):
                self.assertAllow(self.call(tool, GRADER, **tool_input))

    def test_every_other_subagent_is_blocked(self) -> None:
        """A reviewer, a similarly named agent and an agent with no name get no key."""
        for agent in ("quiz-reviewer", "grade-reviewer", "lesson-writer", "graders", "Grader", ""):
            with self.subTest(agent=agent):
                payload = self.call("Read", file_path="keys/0001.json")
                payload["agent_type"] = agent
                payload["agent_id"] = "a2"
                self.assertBlock(payload)

    def test_a_subagent_with_an_id_but_no_name_is_blocked(self) -> None:
        """An agent_id alone does not make a call the grader's."""
        payload = self.call("Read", file_path="keys/0001.json")
        payload["agent_id"] = "a3"
        self.assertBlock(payload)

    def test_the_grader_keeps_no_extra_rights(self) -> None:
        """Allowing the grader changes nothing for the main conversation in the same workspace."""
        self.assertAllow(self.call("Read", GRADER, file_path="keys/0001.json"))
        self.assertBlock(self.call("Read", file_path="keys/0001.json"))


class ProtocolTests(GuardTestCase):
    """What the guard does with input it cannot trust: it blocks, it does not crash open."""

    def test_unreadable_input_blocks(self) -> None:
        """Not JSON, an empty string, a JSON list and a non-object tool input all exit 2."""
        for raw in ("not json", "", "[]", '{"tool_name": "Read", "tool_input": "keys/0001.json"}'):
            with self.subTest(raw=raw):
                code, err = run_guard(raw=raw)
                self.assertEqual(code, 2)
                self.assertIn("keys", err)

    def test_other_tools_are_not_the_guards_business(self) -> None:
        """Write, Edit and the rest pass: the hook is registered only for the read tools."""
        for tool in ("Write", "Edit", "WebSearch"):
            with self.subTest(tool=tool):
                self.assertAllow(self.call(tool, file_path="keys/0003.json", content="{}"))


class RegistrationTests(unittest.TestCase):
    """settings.json registers the guard on the tools the script covers, and fails closed."""

    def test_the_hook_is_registered_for_every_read_tool_and_fails_closed(self) -> None:
        """One PreToolUse entry matches Read, Grep, Glob, Bash and PowerShell, with onFailure block."""
        settings = json.loads(SETTINGS.read_text())
        entries = settings["hooks"]["PreToolUse"]
        self.assertEqual(len(entries), 1)
        matcher = entries[0]["matcher"].split("|")
        self.assertEqual(sorted(matcher), ["Bash", "Glob", "Grep", "PowerShell", "Read"])
        hook = entries[0]["hooks"][0]
        self.assertEqual(hook["type"], "command")
        self.assertEqual(hook["onFailure"], "block")
        self.assertIn("$CLAUDE_PROJECT_DIR/.claude/hooks/keys_guard.py", hook["command"])
        self.assertTrue(GUARD.exists())

    def test_the_guide_agent_stays_denied(self) -> None:
        """The guard's entry was added beside the existing permissions, not instead of them."""
        settings = json.loads(SETTINGS.read_text())
        self.assertIn("Agent(p3-guide)", settings["permissions"]["deny"])
        self.assertIn("WebSearch", settings["permissions"]["allow"])


if __name__ == "__main__":
    unittest.main()

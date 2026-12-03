# P3 tutor: session notes for other agents

Updated 2026-11-16. Written by the Builder session.

## State
- Step: c3-split, quick rounds. c1-skills and c2-review are snapshotted (configs/) and their major reviews written.
- Skills in tutor/.claude/skills/: teach, tutor, quiz, grade (all built in c1-skills rounds 1-7).
- tutor/CLAUDE.md routes questions to /tutor, quizzes to /quiz, grading to /grade, lessons to /teach.
- c2-review Round 1: built subagent grade-reviewer (tutor/.claude/agents/grade-reviewer.md); grade skill runs a review loop (draft in drafts/grades/, at most 2 passes, record in review-records/).

- c2-review Round 2: built subagent quiz-reviewer (tutor/.claude/agents/quiz-reviewer.md); quiz skill runs a review loop (drafts/quizzes + drafts/keys, at most 2 passes, record review-records/NNNN-quiz.md). Checks that items test ideas a lesson teaches in its main text (student's ask); in the bench quiz workspace there is no lesson, so it falls back to the objective's core.

- c2-review Round 3: built subagent lesson-reviewer (tutor/.claude/agents/lesson-reviewer.md, one reviewer with four sections, has WebSearch/WebFetch for fact-checks); teach skill runs a review loop (drafts/lessons/, at most 2 passes, record review-records/NNNN-lesson.md). Teach scenario limit is 45 min / 200 turns: check run.json for timeout after the next teach run.

- c3-split Round 1: built subagent lesson-planner (tutor/.claude/agents/lesson-planner.md, tools Read/Glob/Grep/Write); teach step 3 starts it after sources are chosen, plan goes to drafts/plans/NNNN.md, teach writes the draft from the plan to each section's word budget. Reviewers from c2-review unchanged. c2 major review asked next for more quiz items, mostly mcq (not yet acted on).

- c3-split Round 2: built skill cheatsheet (tutor/.claude/skills/cheatsheet/SKILL.md), a new SKILL not a subagent, at the student's request; tutor/CLAUDE.md routes study-sheet requests to /cheatsheet. The bench never starts it, so only live tries show it; its With and without needs a live try, not a bench run. Student said the planner-made lesson was well written, more detailed, a little harder to read.

- c3-split, second "Round 2" (duplicate heading, the student's): built subagent cheatsheet-planner (tutor/.claude/agents/cheatsheet-planner.md); cheatsheet skill step 4 starts it, plan at drafts/plans/<slug>.md. Student said the cheat sheet was hard to read and only restated the lesson. Live-try only; the bench never runs /cheatsheet.

- c3-split Round 4: built subagent lesson-designer (tutor/.claude/agents/lesson-designer.md, tools Read/Glob/Grep/Edit/Write, edits the draft in place); teach step 4 leaves figure placeholders, step 5 starts the designer, then review loop (step 6). Pipeline order: lesson-planner -> teach writes draft -> lesson-designer -> lesson-reviewer loop -> final. Student said the planner-built cheat sheet is much better. Check run.json for time/turn limits after the next teach run (45 min / 200 turns).

- c3-split Round 5: built skill progress-review (tutor/.claude/skills/progress-review/SKILL.md) at the student's request; routed from tutor/CLAUDE.md and the tutor skill's redirect line. Chat-only output, never opens keys/. Bench never runs it, live tries only. Student said the lesson-designer's figures are better than without it.

- c3-split Round 6: built subagent lesson-writer (tutor/.claude/agents/lesson-writer.md, tools Read/Glob/Grep/Write/WebSearch/WebFetch). The 'voice of a lesson' rules moved from teach/SKILL.md into the writer. Teach pipeline now: lesson-planner -> lesson-writer (draft, figure placeholders) -> lesson-designer -> lesson-reviewer loop -> final lesson. Student said progress-review needs more course material to be useful.

- c3-split Round 7: built subagent references-finder (tutor/.claude/agents/references-finder.md), two modes: find (teach step 2, before the planner; writes drafts/sources/NNNN.md and RESOURCES.md) and check (teach step 6, after the designer; writes drafts/sources/NNNN-check.md, teach fixes the draft). Teach pipeline now: finder(find) -> planner -> writer -> designer -> finder(check) -> reviewer loop -> final. Student unsure the writer step was worth its cost; the full pipeline cost is ~3M tokens, 10.6 min in the last run (before the finder).

- final Round 1 (optional, reviews/final.md): REMOVED subagent references-finder (file deleted), per the student's c3-split Round 8 thoughts (28.2 vs 10.6 min, +20% tokens). configs/c3-split still holds it. Teach pipeline in final: planner -> writer -> designer -> lesson-reviewer loop -> final; teach does its own source search (step 2). Its entry in reviews/components.md stays for the student (Kept in final: no, because...). Student's Run line and My thoughts under final Round 1 are still TODO. c3-split Round 8's What Changed is still TODO markers.

- final: added the keys guard. tutor/.claude/hooks/keys_guard.py + a PreToolUse hook in tutor/.claude/settings.json (matcher Read|Grep|Glob|Bash|PowerShell, python3, onFailure block). ALLOWED_AGENTS = {grader} (that subagent does not exist yet). Blocks any folder named keys (also drafts/keys), wildcard/brace expansions to it, recursive searches/finds/copies over a folder holding one, eval/base64/inline interpreters. Write is not guarded. Fail closed. Tested by hand in the scratchpad (42 cases), no tests/test_guard.py yet (student's file to ask for). CONSEQUENCE: /grade in the main conversation can no longer read the key; quiz skill's reads of earlier keys and the quiz-reviewer's reads of drafts/keys are blocked too. Next: a grader subagent (new subagent round in reviews/final.md) and grade skill delegating to it.

- final: built subagent grader (tutor/.claude/agents/grader.md, tools Read/Glob/Grep/Write/Edit): the only agent the keys guard allows. Grade skill step 1 starts it to write drafts/grades/NNNN-sN.json; main reads only the draft; grade-reviewer can no longer read the key (guard) so its checks use the draft's rationale and the lessons; verdict/key findings go back to the grader. Still unbuilt: tests/test_guard.py, and a live check that grade-s1 verdict agreement is back to 1.00. Inventory entry 'grader' has With and without as TODO (no round yet in reviews/final.md).

- final: REMOVED subagent lesson-designer (file deleted) at the student's request. lesson-writer now draws the figures itself (inline SVG, per LESSONS.md); teach step 5 (design) gone, steps renumbered. Teach pipeline: planner -> writer (figures included) -> lesson-reviewer loop -> final lesson. Its entry in reviews/components.md stays for the student (Kept in final). configs/c3-split still holds the designer.

- final: REMOVED subagent lesson-writer (file deleted) at the student's request; the teach skill writes the draft lesson itself again (step 4 now holds the writer's rules and a restored 'The voice of a lesson' section). Teach pipeline in tutor/: lesson-planner -> teach writes the draft (figures included) -> lesson-reviewer loop -> final lesson. configs/c3-split still holds writer and designer. The lesson-writer entry in reviews/components.md stays for the student.

- final ABLATION (not a quick round; nothing written in reviews/): removed subagent grade-reviewer (file deleted). Grade skill now: grader writes grades/NNNN-sN.json directly, no draft, no review loop, no review-records; main reads the file, writes the learning record and NOTES, offers the practice quiz. Intended for a snapshot like final-minus-grade-reviewer, run on the grade scenarios (--only grade-s1,grade-s2), then `git restore tutor/` brings final back, but only to what is committed: the earlier final changes are committed, only this ablation edit is not, so snapshot final-minus-grade-reviewer from this state and then restore.

## Open points
- The student's PREFERENCES.md asks for concise feedback; their c1 review says short feedback on missed items was not enough. The checklist in grade-reviewer.md (check 11) encodes the c1 review's wish. PREFERENCES.md is the student's to edit.
- reviews/components.md: the grade entry says Round 8 (with) but c1-skills.md has only Round 7; the student owns that line.
- reviews/c1-skills.md heading "### Round  7" has two spaces; p3 check may miss it.
- Student-reported: Claude Code predicts the learner's typed answer during quizzes (shows answers); not a tutor issue.

## Rules in force
- Do not write the student's parts of reviews/ (thoughts, ratings, Purpose/Review/Kept in final).
- Ask before any p3 bench run (cost) and before committing or pushing.
- Never credit Claude in files or commits.

## Blind compare results, 2026-12-02 (c0-baseline vs final, agent-architecture)

| job | pairs | baseline | final | tie | p | could tell |
|---|---:|---:|---:|---:|---:|---:|
| teach (220148) | 2 | 0 | 2 | 0 | 0.50 | 0/2 |
| quiz (221024) | 2 | 0 | 1 | 1 | 1.00 | 0/2 |
| grade (221503) | 24 | 4 | 19 | 1 | 0.003 | 1/24 |
| tutor (221932) | 12 | 4 | 7 | 1 | 0.55 | 0/12 |

- Only grade is significant; reasons mostly "bullet points easier to read".
- tutor: final's expected-behavior share 0.33 vs baseline 0.58 — regression to look into.
- Cost: final is ~5-7x tokens, ~3x minutes on teach/quiz/grade; tutor ~equal.

## PREREG status, 2026-12-02
- `p3 check --final`: PREREG passes; sections 1-4 committed (16118aa) before first length-study run and unchanged since. Section 5 written but NOT committed.
- Length-study compares: 222317 (10 min) and 222742 (60 min), final 2-0 each, could tell 0/2. No 30-min final cell; final has 2 runs at 10/60 (design said 3).
- Section 5 "contradicted" is right by the rule (60 min: c1 1.00 x3, final 0.83 x2, no overlap). But final's 0.83 is a MISSING fact (facts_present = facts_correct = 0.83), not a wrong one.
- Only hand-in FAIL left: DECISIONS.md TODO at line 134.

## Hand-in review, 2026-12-02 (Builder, read-only)
- `p3 check --final`: 44/44. test_guard 18/18 OK; 4 template tests fail (expected in a filled repo; template-ci runs only in the template repo).
- Told the student (they fix in their own words): DECISIONS §3 cites tutor "behavior met" as a lesson metric; §6 calls c1 ratings "c0"; §4 omits what was kept, no number, and `---` directly under text makes a setext heading; §2 says quiz-reviewer didn't pay but components says kept; §7 uses live grading times, not bench output; tutor behavior met regression (c0 0.61 -> final 0.33) never discussed.
- PREREG §5: final m60 0.83 is a missing fact (present=correct=0.83), not wrong; tokens/min denominator is requested min x length ratio, unstated; last paragraph contradicts DECISIONS §3/§4.
- reviews/final.md major review: all criterion text, Live tries, Compared-with-previous still TODO (check doesn't require).
- Uncommitted: DECISIONS, PREREG §5, REPORT, reviews/, tutor/ learner files (databases session replaced agent-architecture ones).

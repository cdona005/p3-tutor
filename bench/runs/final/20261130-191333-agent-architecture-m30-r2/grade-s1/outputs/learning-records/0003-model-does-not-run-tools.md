# Open misconception: the model runs the tools itself (M4), and remembers across sessions (M3)

Quiz 0001 (s1) shows Riley holds the loop at a high level but believes the model itself executes tools inside a single call (q2, q4), and that it remembers earlier sessions automatically (q6).
Next lessons on tool calling and memory should start from: the model only outputs text, the program runs every tool, each step is a separate model call, and memory exists only if the program puts it in the input.

**Evidence:** quiz 0001, submission s1, items q2 (chose a), q4 (answered 1, not 4), q6 (claimed memory of past tool picks); q1 and q3 correct, q5 missing the why.

**Implications:** Cost per request depends on counting model calls, so q4's idea matters for the budget. Submission s2 is a later retake and is not yet graded; compare it to see whether this is corrected.

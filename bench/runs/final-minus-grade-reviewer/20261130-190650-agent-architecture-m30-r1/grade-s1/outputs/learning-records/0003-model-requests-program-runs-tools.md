# Misconception to fix: Riley thinks the model runs tools itself (M4)

Quiz 0001 (submission s1) shows Riley holds the loop concept (q1) and the need for a step limit (q3), but believes the model executes tools itself (M4): q2 chose "the model opens the booking system", q4 answered 1 model call for a three-tool request. Riley also claimed the model remembers earlier tool choices across sessions (M3), and did not say why a tool result is sent back to the model (q5).
Next lessons should trace one request as numbered steps, labelled model call or program action, before moving on to memory.

**Evidence:** quiz 0001, submission s1, items q2, q4, q5, q6; grades/0001-s1.json.

**Implications:** Context and memory teaching must start from "each model call sees only what the program sends", which addresses M3 and M4 together. Submission s2 (taken later) may show whether this was corrected.

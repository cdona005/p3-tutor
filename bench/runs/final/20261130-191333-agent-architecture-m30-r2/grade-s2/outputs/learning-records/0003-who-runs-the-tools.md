# Open misconceptions: the model runs the tools (M4) and an agent needs no stopping condition (M6)

On quiz 0001 (submission s2, spaced practice) Riley knows the model outputs a tool request (q2) and that results go back as the next input (q5), but wrote that the model runs the tools itself (M4, q4) and chose "left to run longer, it will eventually fix the bug" (M6, q3).
Riley also thinks the model picks a tool by its name alone, not its full description (q6).

**Evidence:** quiz 0001, submission s2, items q3, q4, q6.

**Implications:** Teach who does what in the loop (model requests, program runs and calls again), the step limit as a program-side safeguard, and tool descriptions, which is the mission's tool-description skill. Cost link: tool runs cost no model calls.

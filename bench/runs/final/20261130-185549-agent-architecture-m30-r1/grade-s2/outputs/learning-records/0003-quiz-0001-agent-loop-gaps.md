# Quiz 0001 (second attempt): loop shape and tool requests are solid; stopping, who runs tools, and tool descriptions are not

Riley picked the agent loop as the defining feature (q1), knows the model only emits a tool request (q2), and knows the result goes back as the next input (q5).
Open problems: M6 (Riley picked "left to run longer, it will eventually fix the bug", so the loop needs no stopping condition), M4 (in q4's reasoning, "the model runs" the tools; the program does), and q6 (answered that the model picks a tool "by the name", not its description).

**Evidence:** quiz 0001, submission s2, items q3, q4, q6 (q1, q2 and q5 correct).

**Implications:** Teach stopping conditions (step limit, repeated-failure detection), who does what in the loop, and writing tool descriptions before context and memory. Tool descriptions are directly in the mission.

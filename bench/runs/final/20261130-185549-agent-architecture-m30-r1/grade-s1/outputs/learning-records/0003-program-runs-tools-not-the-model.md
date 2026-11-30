# The model does not run tools; the program does, one model call per step (open misconception)

In quiz 0001 (submission s1) Riley held the belief that the model runs the tools itself (M4): they chose "the model opens the booking system" for q2 and counted 1 model call for a three-tool request in q4.
Riley also said the model remembers earlier sessions on its own (M3) and gave only the what, not the why, of feeding a tool result back (q5).
Riley does know the loop defines an agent, that a step limit stops a stuck loop, and that the model picks tools from names and descriptions it is sent.

**Evidence:** quiz 0001, submission s1, items q2, q4, q5, q6 (wrong or partial); q1, q3 correct.

**Implications:** Before context and memory, teach that the model only outputs a tool request, the program runs it, and each result becomes input to a new model call (3 tools = 4 calls). Teach that nothing persists between sessions unless the program supplies it. Not yet corrected; submission s2 (a later retake) is still ungraded.

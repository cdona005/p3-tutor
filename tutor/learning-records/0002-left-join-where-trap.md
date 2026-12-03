# Holds M1: a WHERE on the right table after a LEFT JOIN still keeps every left row

On quiz 0001 the learner counted one row per customer for a LEFT JOIN with a right-table WHERE filter, and chose FULL where only one side's orphans mattered and CROSS for a two-sided mismatch.
They did get the LEFT JOIN + IS NULL pattern and the left-table filter in WHERE right.
Next: practice right-table filter placement (ON vs WHERE) with row counts, then "whose unmatched rows must appear" choices between LEFT, FULL and CROSS.

**Evidence:** quiz 0001, submission s1: q1 (M1), q3, q4 wrong; q2, q5 correct.

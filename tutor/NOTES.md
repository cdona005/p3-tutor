# Notes

## The learner

- Learning SQL; mission not yet stated (asked at the end of lesson 0001).
- Says they know what every join type is and what it returns, but mix up which join a real question needs (2026-11-30).
- Wants concise, direct, bullet-style material; no praise; CS examples.
- Wants complete, runnable queries in examples: flagged the lesson 0001 predict prompt for having no SELECT (2026-12-02). Fixed in the lesson; write every query in full from now on.

## Objectives

- O1: Given a question in plain English, choose the right JOIN (INNER, LEFT, RIGHT, FULL OUTER, CROSS, self join, or LEFT JOIN ... IS NULL for "no match") and place filters correctly in ON vs WHERE. Lesson 0001, quiz 0001.

## Misconceptions (ids shared with quizzes)

- M1: a LEFT JOIN always keeps every left row, whatever the WHERE says.
- M2: `col = NULL` finds missing values.
- M3: `IS NULL` finds unmatched rows in any join, including INNER.
- M4: any join keeps all rows of the first table (INNER acts like LEFT).
- M5: a LEFT JOIN finds mismatches on both sides.
- M6: a self join needs a special keyword, or works without aliases.

Observed: M1 (quiz 0001 q1, 2026-12-02). Also chose FULL for a one-sided self join (q3) and CROSS for a two-sided mismatch (q4); no id for those.
Shown correct: LEFT JOIN + IS NULL anti-join (q2); left-table filter goes in WHERE (q5).

## Next

- Likely next lessons: duplicates and COUNT after one-to-many joins; NOT EXISTS / NOT IN vs the LEFT JOIN anti-join.

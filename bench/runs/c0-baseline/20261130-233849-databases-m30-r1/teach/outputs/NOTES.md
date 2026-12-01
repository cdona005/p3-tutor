# Notes

The learner knows other programming languages, like Java and Python and understands data structures, but has never worked with a database or DBMS.

They do not know how to query databases, what SQL is, and what is important when designing a database schema. They have never seen a ER diagram.

## Working notes

- Lesson 0001 (O2, 30 min) teaches SELECT/FROM/WHERE/JOIN with a coffee-shop customers/orders example; quiz 0002 checks it with an authors/books schema. Not yet attempted, so no evidence of learning yet.
- Likely traps for a Java/Python programmer: `= NULL` instead of `IS NULL`, thinking LEFT/RIGHT is about importance rather than table order, and joining on the wrong columns. Quiz distractors use M3 (inner join keeps unmatched rows), M4 (confusing which side LEFT/RIGHT keeps), M5 (joining on the wrong columns), M6 (using a column from a table that is not in the query).
- Next lesson idea: ORDER BY, GROUP BY and aggregates; a source on schema design/ER diagrams is still missing in RESOURCES.md.

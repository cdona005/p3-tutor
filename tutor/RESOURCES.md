# SQL Resources

## Knowledge

- [PostgreSQL 18 docs, 2.6 Joins Between Tables](https://postgresql.org/docs/18/tutorial-join.html)
  Official tutorial: inner joins drop unmatched rows, a left outer join keeps every left row and fills the right columns with nulls, self joins. Use for: what each join keeps; the primary source for choosing a join.
- [PostgreSQL 17 docs, 7.2 Table Expressions (Crunchy Data mirror)](https://access.crunchydata.com/documentation/postgresql17/17.1/queries-table-expressions.html)
  Official reference syntax for joined tables: INNER, LEFT, RIGHT, FULL, CROSS, ON and USING. Use for: exact join semantics and syntax.
- [LearnSQL: What Is the Difference Between WHERE and ON in SQL JOINs?](https://learnsql.com/blog/where-and-on-conditions-sql-join/)
  Worked example of a WHERE filter on the right table turning a LEFT JOIN into an inner join, and the two fixes. Use for: the ON vs WHERE trap.
- [Broadcom KB: SQL clause ON versus WHERE](https://knowledge.broadcom.com/external/article/16455/sql-clause-on-versus-where.html)
  Explains that a failed ON predicate keeps the left row with nulls, and the LEFT JOIN plus IS NULL pattern for rows with no match. Use for: anti-joins.

## Wisdom (Communities)

None verified yet.

## Gaps

- A moderated community link for SQL query help (a search did not return a usable dba.stackexchange.com page); find one next session.

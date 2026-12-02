# Review record: lesson 0001 (O2, SQL SELECT, WHERE, JOIN)

## Pass 1: 8 findings
- Wrong claim that `ON posts.id = users.id` pairs post 10 with Ana: changed to say it silently returns zero rows (no post id equals a user id).
- Claim that a join with no `ON` is a CROSS JOIN: changed to say a plain JOIN without ON is a syntax error and CROSS JOIN is its own join, cited to the PostgreSQL docs.
- LEFT JOIN wording presented as a docs quote: rewritten as a paraphrase with a named citation.
- Long quote-style link anchors: replaced with page names.
- Worked example never showed an unmatched row: changed the filter to `views < 100`, so the anonymous post appears.
- AND/OR precedence and aliases missing: added a line on precedence and a brief note deferring aliases.
- Prose too dense versus the bullet preference: converted the WHERE rules and the anti-join explanation to bullets.
- Footer named quiz 0002 before it existed: left, because quiz 0002 is written in the same pass.

## Pass 2: 5 findings
- Quiz 0002 mentioned but not existing: left, quiz 0002 now exists.
- "Ends with an exercise" was inaccurate: changed to "contains an exercise".
- FULL JOIN section opened with a definition: added an opening question.
- Dense misconception box: split into two boxes.
- Long prose against the bullet preference: left; the plain-words-first explanations stay in prose, with bullets for lists and rules.

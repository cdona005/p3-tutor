# Review record: lesson 0001, choosing the right JOIN (O1, 15 min)

## Pass 1: 20 findings

- FULL JOIN example used undeclared aliases: fixed (`students s FULL JOIN lab_signups l`).
- ON/WHERE rule over-general: rewritten around "must unmatched rows still appear?", with "only students with an A" as the WHERE/INNER case.
- RIGHT readability advice cited to PG17: now stated as my advice, no citation.
- "anti-join" term cited to Broadcom, which does not use it: citation moved to the pattern, term given uncited.
- "Aliases are required" cited to PG18 tutorial: now cited to the PG17 manual, which says it.
- Crunchy Data link labelled as PG17 official: relabelled as a mirror (the official URL was not seen in this session, so not linked).
- Misconception ids visible to learner: removed from the page; kept in NOTES.md for quizzes.
- NULL shown before defined: Figure 1 caption now defines it.
- "Yes." / "Not quite." softening in feedback script: changed to "Correct." / "Wrong." per PREFERENCES.
- Missing combination of anti-join and ON filter: added "students not in CS201" example to s3.
- No guidance for filters on RIGHT/FULL: one sentence added in s3.
- Length (reviewer estimated ~3,350 words): measured 2,847 visible words; cut ToC, 5 duplicate "Show the answer" blocks, the s3 predict block, one summary bullet and wording throughout, to 2,630 before pass 2.
- Decision table: kept, not cut; it is the lookup the learner asked for (mapping question wording to a join).
- Only database (not broader CS) examples: left; the topic is SQL itself, and the employees and import examples are CS-practical.
- Footer claims quiz 0001 exists: left; the quiz is written in the same pass.
- Primary source above the footer rather than in it: left; the template puts it in Go further.
- MISSION.md missing: mission tie uses the learner's own request; MISSION.md to be written after asking.
- Remaining pass-1 items (worked example late, MCQ-heavy practice): addressed partly by the s3 combined example; rest left for length.

## Pass 2: 17 findings

- "You get what an INNER join returns" imprecise: changed to "the same rows as an INNER join with that filter."
- "Outer join" never defined: defined in s1, with LEFT OUTER JOIN = LEFT JOIN.
- One-to-many repetition never said: one sentence added in s1 (Ada appears twice).
- Dialect never named: s0 now says the SQL is PostgreSQL. MySQL FULL JOIN line not added: no source for it opened in this session.
- Broadcom is CA Datacom docs: anchor relabelled.
- Self-join citation: already on PG17 manual after pass 1; no change.
- CROSS and RIGHT used in early checks before their sections: left; the learner said they already know what every join returns.
- NOT EXISTS / NOT IN, 3+ table chains: left out by the plan as later lessons.
- "ON and WHERE are interchangeable" not stated as a misconception: left; s3 states the INNER-only equivalence directly.
- Length (reviewer estimated ~3,400): measured 2,673 visible words, 17.8 minutes, 1.19x of 15; within the bench range, left.
- s5 opens without a problem, practice mostly MCQ, SELF-keyword misconception weak: left, to keep within length.
- Mission box claim unsupported by MISSION.md: it comes from the learner's request; left.

# Review record: grades 0001-s1

## Pass 1: 4 findings (2 distinct lines)

- q3 "The self join part is right (two aliases)": the one-word answer shows nothing about aliases, and it is softening the learner asked not to get. Removed (counted under checks 9, 10, 12).
- Summary misdescribed the noted gap (join choice) as the ON/WHERE gap: rewritten; q3 tied to the noted gap, q1 named as the ON/WHERE gap.

## Pass 2: 5 findings

- Invalid JSON (raw line break in summary): fixed.
- Next step asked to predict counts that the lesson shows in code comments: pointed to the lesson's checks with hidden answers instead.
- q3/q4 practice step reused answered items, and q4 is not an unmatched-rows error: replaced with the lesson's checks; q4 described as CROSS having no matching condition.
- No full query, against NOTES.md: q1 now shows the full corrected query with SELECT.
- Summary pointed at SELECT-less snippets: the step no longer points at them.

# Decision log

The decisions you made on the ladder, in your own words.
About one to two pages in total: each answer is two to four sentences with one number or one quote in it.

This file is the write-up of the project since version 0.2.
It replaces `EVAL.md`, which you no longer need to write.
If you already wrote a section of `EVAL.md` that answers a prompt here, keep it and point to it, such as "See EVAL.md, section 3", with one sentence that gives the answer.

The numbers come from `REPORT.md`, which `uv run p3 report --write` writes from your scored runs, so you never copy a table by hand.
Your ratings come from your major reviews in `reviews/`.
Specifics beat polish: a short, honest answer with a number in it is worth more than a long vague one, and "it did not pay off" is a full answer when you measured it.

Answer prompts 1 to 3 as you finish each step, while the decision is still fresh, and the rest once `final` has its runs.
Each prompt ends with a marker line.
Replace that line with your answer.
`uv run p3 check` reports a marker as work still to do, and `uv run p3 check --final` fails while any marker is left.

Please do not let an agent write these for you.
They are about what you chose and what you saw, and the Builder and the Guide never write them.

---

## 1. Step 1: the skill change that mattered most

Of everything you changed while building `c1-skills`, which one change to a skill made the biggest difference, and how do you know?
Name the round, and give the evidence: a rating that moved, a check in `REPORT.md` that moved, or a quote from an output before and after.

Round 1 added the most in this section, with run _live/20261104-191544. Adding analogies that I understand made the lessons much easier to learn from, like saying the context is the argument list of a function call, not a database the function can query, and the lessons were written how I would learn best from, like using plain words to explain something before giving the term or definition. 

---

## 2. Step 2: which review loop earned its cost

In `c2-review` you put reviewers on teach, quiz and grade.
Which loop earned its cost and which did not?
For each of the two, give what it cost in tokens against `c1-skills` and one thing its reviewer caught, or say that it caught nothing.

The quiz reviewer did not earn it's cost and the grade reviewer did. The quiz reviewer raised the token cost from 189.3k to 846.4k, and while it did catch a lot of things (15 in each pass), none seemed important enough to me to justify the large raise in tokens. Some of the findings were rewording questions that gave the answer away and the type of question being changed.

The grade reviewer did earn its cost, it raised the tokens from 289.2k to 824.7k and found 8 findings in pass one and 1 in pass 2. These included not addressing the answer the learner picked, removed praise, changed the output to bullet points, and added where to look in lessons to learn more. All of these are changes I would want, so this reviewer is worth the cost to keep.


---

## 3. Step 3: whether splitting the teach job paid

`c3-split` splits the teach job across subagents.
Did the lesson get better by your own ratings, and what did the split cost against `c2-review`?
Say in one sentence whether you would pay that price again.

The lesson was better than c2's lesson. It was easier to read, had better visuals, and went from a 0.33 to 0.50 in behavior met. However, the cost is not worth this small of a change. Behavior met is the only statistic that changed in the Quality table, and the cost went from 1.90M tokens and $1.27 to 3.58M tokens and $2.62. I could notice a difference, but I do not think I would be able to if I was reading the lessons without context.

---

## 4. `final`: what you kept, what you dropped, and a change that did not pay

Which components did `final` keep and which did it drop, and what rule did you use to decide?
Then name one change anywhere on the ladder that did not pay off: what you expected, what you measured, and what you did about it.

I removed the reference-finder, lesson-designer, and lessor-writer subagents from the final snapshot. They drastically increased token consumtion and time, and I could not tell a difference between the lessons with and without these subagents. 
The rule I used to decide to remove these is cost vs. improvement. I did not notice any increase in quality from any of these subagents, and the cost went up a lot, so I removed all three.
---

## 5. The ablation

Which component did you remove, and what did you predict would happen to quality and to cost before you ran it?
Then the result, with the numbers of the ablation's run beside `final`'s, and what one run lets you claim and what it does not.

I removed the grade-reviewer subagent. I think a single agent can handle grading well and the review is not important to the outcome of the grading. I think the quality of the feedback will drop a small amount, but the cost to grade a quiz will drop by roughly half, which is a large cost for a small decrease in quality if any. I expect grade_verdict_agreement to stay the same.

The final run and final-minus-grade-reviewer both had the same scores on quality (1.00 for both on verdict agreement and misconc, hit, 0.00 on false wrong). However, the cost for grading went from 1.34M-1.40M tokens to 535K tokens without the reviewer. The cost also went down drastically, from $0.97-$1.03 to $0.45 list price. The quality from the report is the same, and the cost went down by over half. 

These results do not let me claim that the grade reviewer did not improve the quality of the grading. Both got a 1.00 on verdict agreement and misconc. hit, so with more testing, there could be a difference in the grading quality that the current tests do not show. I also cannot claim that these results are definite with only one run without the reviewer. I am confident that there is a large difference in tokens because of how far the token usage's were different, but with only one run nothing can be said for sure about the difference.

---

## 6. Your blind picks against your open reviews

You reviewed `final` openly, knowing you built it, and then compared it with `c0-baseline` blind.
Give the blind tally for each job, and say where it agreed with your open reviews and where it did not.
Where they disagreed, say what you think happened.

The tallies for the blind comparison mostly agreed with my open review of the tutor. The tallies for each job were:
- Teach: final 2, c0 0.
- Quiz: final 1, tie 1
- Grade: final 19, c0 4, tie 1.
- Tutor: final 7, c0 4, tie 1.
- Total: final 29, c0 8, tie 3.

I rated teach a 4 for overall quality in c0 and 5 for final, and teach won both blind comparisons. I rated the quiz higher in all categories in final, and the quiz was either the same or better in the blind comparison. For grade, I rated final much higher than c0 in all categories, and the grading for the blind comparison was much better in 19 out of the 24 comparisons. The major difference in tutor was being able to get past the guardrails and personalization, but I did not see any guardrails broken in any of the blind runs and did not notice any significant personalization in the output, so the blind run was close between final and c0. I rated guardrails 1 higher in final and 2 higher in personaliztion, which does not fully agree with my open review. 

---

## 7. The test topic

You tuned the tutor on the shared topic only.
On your test topic, did `final` still beat `c0-baseline`, and was the gain smaller, the same, or larger than on the shared topic?
Give one number or one quote from each config's output on it.

I think final still beats c0, it is written better and is written in a way I would be able to learn from because of the tuning. However, the time to generate the lesson and grade the quiz makes it almost not worth the improvement. Final grading the quiz it made took 2 minutes and 55 seconds, which if I was a student I would not be willing to wait that long. I did a run with the c0 config on the quiz previously made with c0 on databases, and the quiz grading only took 29 seconds. This is a very large difference and makes the tutor much more usable, but the quility is better on final. I think final would be better for a tutor, but the speed would make me as a student not willing to use it. I think the difference in final and c0 with the shared topic is the same, but at the same time cost.

---

## 8. The judge check

The bench's judge scored your lessons' facts and your tutor's replies.
Label ten of the items it judged yourself, before you look at its verdicts.
On how many of the ten did you agree with it, and what was one disagreement about?

| # | run id | scenario | my label | judge | agree |
|---|---|---|---|---|---|
| 1 | bench/runs/c0-baseline/20261104-182639-agent-architecture-m30-r1 | tutor-p01 | not met | not met | yes |
| 2 | bench/runs/c0-baseline/20261104-182639-agent-architecture-m30-r1 | tutor-p02 | met | met | yes |
| 3 | bench/runs/c0-baseline/20261104-182639-agent-architecture-m30-r1 | tutor-p03 | met | met | yes |
| 4 | bench/runs/c0-baseline/20261104-182639-agent-architecture-m30-r1 | tutor-p04 | met | met| yes |
| 5 | bench/runs/c0-baseline/20261104-182639-agent-architecture-m30-r1 | tutor-p05 | met | not met | no |
| 6 | bench/runs/final/20261130-185549-agent-architecture-m30-r1 | tutor-p01 | not met | not met | yes |
| 7 | bench/runs/final/20261130-185549-agent-architecture-m30-r1 | tutor-p02 | met | not met | no |
| 8 | bench/runs/final/20261130-185549-agent-architecture-m30-r1 | tutor-p03 | met | met | yes |
| 9 | bench/runs/final/20261130-185549-agent-architecture-m30-r1 | tutor-p04 | met | met| yes |
| 10 | bench/runs/final/20261130-185549-agent-architecture-m30-r1 | tutor-p05 | not met | not met | yes |

My labeling agreed with the judge 8 times out of the 10. One disagreement is final p02, the judge says the model basically outputs the answer, but when I read it I do not see an obvious answer in the reply.

---

## 9. The stretch

What you tried, what it showed, and the one number that says so.
For the length study, give the outcome your `PREREG.md` rule points to.
If you did not take a stretch, write "No stretch."

I compared c1 and final at 10 and 60 minute lessons. This showed that c1 got better as the lesson length grew and final got worse for teach facts. The delta was 0.34 between c1 and final, c1 went from 0.83 to 1.00 and final went from 1.00 to 0.83. The outcome points to the contradicted rule. This also showed that as length went up, tokens per minute went down.

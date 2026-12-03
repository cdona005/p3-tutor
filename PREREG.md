# Pre-registration: the length study

This file is for 598E students, for whom the length study is the required rider, and for 498E students who chose it as their stretch.
Everyone else can ignore it or delete it.

A pre-registration is a claim you write down, with the analysis that will judge it, before you can see the answer.
Its value is that the claim can be wrong in a way anyone can check, and that you cannot bend it afterwards to fit the numbers.
A clear "no difference as large as the one I cared about" scores as well as a confirmation, so you have no reason to hedge.

**Git history is how I will know the order.**
Fill in sections 1 to 4 and commit this file before the first of the eighteen length-study runs.
`uv run p3 check --final` reads `git log` and confirms that the commit came first.
After that commit, do not edit sections 1 to 4.
If something must change, add a dated entry in section 6 and leave the original as it was.
Section 5 you write at the end, after the runs and the comparisons.

Each section that needs your words ends with a marker line.
Replace that line with your answer; `uv run p3 check --final` fails while one is left.

The design is fixed: two configs, three lengths, three teach-only runs in each cell, on the shared topic.

| | 10 minutes | 30 minutes | 60 minutes |
|---|---|---|---|
| `c1-skills` | 3 runs | 3 runs | 3 runs | 
| `final` | 3 runs | 3 runs | 3 runs |

```
uv run p3 bench --config c1-skills --only teach --minutes 10 --repeats 3
uv run p3 bench --config c1-skills --only teach --minutes 30 --repeats 3
uv run p3 bench --config c1-skills --only teach --minutes 60 --repeats 3
uv run p3 bench --config final --only teach --minutes 10 --repeats 3
uv run p3 bench --config final --only teach --minutes 30 --repeats 3
uv run p3 bench --config final --only teach --minutes 60 --repeats 3
```

After the runs, one blind comparison per length, each pairing only the study's teach-only runs at that length, three pairs each:

```
uv run p3 compare c1-skills final --job teach --teach-only --minutes 10
uv run p3 compare c1-skills final --job teach --teach-only --minutes 30
uv run p3 compare c1-skills final --job teach --teach-only --minutes 60
```

`--teach-only` matters at 30 minutes, where the ladder's full runs of `c1-skills` and `final` hold a 30-minute lesson too; it keeps them out, so every length is paired the same way.
These three sessions are your second blind comparison of the project, beside `c0-baseline` against `final`, and you make no other on top.
The numbers for every cell come from one command:

```
uv run p3 report --configs c1-skills,final --teach-only
```

---

## 1. Hypothesis

One or two sentences: as the requested length grows from 10 to 60 minutes, which config loses more quality, in which measure, and why you expect it.
For example: "The single-agent `c1-skills` loses more than `final` as lessons get longer, because one context writing a 60-minute lesson drifts from the plan, so its `teach_facts_correct` falls further from 10 to 60 minutes, and `final` wins more of the blind pairs at 60 minutes than at 10."
It should be something you could be wrong about.

As the length increases from 10 to 60 minutes for the lesson, c1-skills will lose more on the teach-facts-correct statistic than final will due to final having multiple agents, so each agent's context will be smaller and drift less from the goal than the single agent c1 teach skill.

---

## 2. The smallest difference that matters

Choose one primary measure now, so you cannot pick the better one afterwards, and say how large a difference in it would matter to a learner, and why that size.
Call it Δ (delta).

Know what three runs per cell can show before you choose.
There are three blind teach pairs at each length, and even 3 of 3 for one config has a two-sided sign-test p-value of 0.25, so no single length can settle a preference on its own.
Across all three lengths there are nine pairs: 8 of 9 gives a p-value of about 0.04, and 7 of 9 about 0.18.
An objective measure, such as `teach_facts_correct` or the judge's level fit, gives three numbers per cell, and you can see a difference only when it is larger than the spread between the three runs.
So choose a Δ that is large enough to matter and large enough for three runs to see.

My primary measure is teach_facts_correct, and a delta of 0.17 across the three runs between final and c1. If final stays at 1.00 and c1 drops to 0.83, then one fact is wrong in every lesson that c1 made. Any amount of incorrect facts in the lesson could confuse the learner, and if the delta is at least 0.17 then I think the lesson should be rewritten to ensure the students learn the correct information.

---

## 3. The measures

Name each measure you will report, and how you will compute it.
At least these:

- **Your primary measure** from section 2, per cell, as the mean and the range of the three runs.
- **The blind comparison** of `c1-skills` against `final` at each length, one session per length, never across lengths, and `final`'s share of the non-tie picks at each.
- **Length accuracy:** `teach_length_ratio` per cell, the lesson's estimated reading time against the minutes requested.
  It is a rough estimate at 150 words a minute, and a "60-minute" lesson that is really 35 confounds every other measure, so say now what you will do with a cell whose lessons miss their length.
- **Cost against length:** tokens per minute of lesson for each config, and whether `final`'s overhead grows in step with length or faster.
  Say whether you divide by the minutes requested or by the estimated minutes.

Primary measure: teach_facts_correct is computed by a judge model by checking if each fact is present and correct. I will read the mean and range of the 3 runs in each cell, then compare across the 10, 30, and 60 minute lesson runs. The judge is also an agent, so it could be incorrect or too strict about how it judges the lesson.

Blind Comparison: For each of the three session (1 per length), I will report how well the lesson teaches the topic, how easy it is to understand and read, and how well the agent followed my preferences. I will not give either point for a tie, and either scoring 2/3 will be considered the better agent. If there are any ties, I will still leave the wins/3 rule because either should not get 100% win if there are ties. So if there is one tie and one agent gets 2 wins, I will still count the score as 2/3 for the winning agent. If there are 2 ties, the agent with the 1 win will be considered the winner of the round.

Length Accuracy: If the length accuracy for a 60 minute lesson comes out less than 0.60 for the long runs, I will keep the cell in the comparisons and read the rest of the metrics with that as a possible reason other metrics changed.

Cost against length: To compare, I will divide by the estimated minutes, as I think that will be a more accurate comparison. I belive final's token per minute will be higher than c1 due to the use of multiple agents to plan, write, and review the lesson. Final will also grow quicker as length increases.

---

## 4. The analysis, and what each result will mean

The comparison is the change from 10 to 60 minutes in your primary measure, for each config, read against the spread of the three runs.
Write the rule now.
This is the default rule, and you can tighten it, but do not loosen it after you see your numbers.

| The result | I will say |
|---|---|
| the two configs' changes differ by Δ or more in the direction I predicted, and the three runs' ranges at 60 minutes do not overlap | supported |
| they differ by Δ or more in the other direction, and the ranges at 60 minutes do not overlap | contradicted: the opposite holds on these runs |
| they differ by less than Δ | no difference as large as Δ on these runs, with the ranges reported |
| anything else | inconclusive with three runs per cell, and I say so |

Then name the threats to validity you will report (lecture 22): blinding failures (your could-tell share at each length), judge bias toward longer outputs (lecture 24), the rough length estimate, and three runs per cell.
Say which one worries you most for your hypothesis.

I will keep the rule as written. 
The biggest threats to the validity of the results is being able to tell which agent wrote the lesson, which could cause the blind test results to be skewed, the judge agent favoring longer lessons, and only comparing 3 runs, which is not enough to make an accurate comparison. 
The threat that I am the most worried about is that there is only 3 runs per cell. Any one lesson being bad from either side could change the results drastically, and the judge model being an agent that can be wrong or too strict can make this happen easily.

---

## 5. Outcome (write this after the fact)

What did each measure show, cell by cell?
Which row of the table in section 4 is it?
Did the lessons meet their lengths, and what did the cost per minute of lesson do?
What would you do next, and what would you want a reader to take from this?

### Quality

| config | minutes | runs | teach facts | teach misconc. | length ratio | dead links |
|---|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 3 | 0.83 | 0 | 0.78 (0.72-0.83) | 0 |
| `c1-skills` | 30 | 3 | 1.00 | 0 | 0.59 (0.57-0.62) | 0 |
| `c1-skills` | 60 | 3 | 1.00 | 0 | 0.53 (0.47-0.61) | 0 |
| `final` | 10 | 2 | 1.00 | 0 | 1.13 (1.07-1.18) | 0 |
| `final` | 60 | 2 | 0.83 | 0 | 0.83 (0.77-0.89) | 0 |

### Cost: teach

| config | minutes | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 3 | 415.8k (391.1k-443.2k) | 16.9k (15.1k-19.0k) | 1.5 (1.4-1.8) | 0.3 (0-1) | 0.41 (0.39-0.42) |
| `c1-skills` | 30 | 3 | 597.4k (357.1k-900.8k) | 26.6k (22.0k-33.8k) | 2.5 (2.1-3.0) | 1 (0-3) | 0.56 (0.48-0.66) |
| `c1-skills` | 60 | 3 | 910.2k (753.2k-990.3k) | 37.0k (34.5k-41.4k) | 3.6 (3.2-4.3) | 1.7 (1-2) | 0.71 (0.66-0.78) |
| `final` | 10 | 2 | 1.57M (1.32M-1.83M) | 81.3k (72.6k-90.1k) | 7.7 (7.1-8.3) | 4 | 1.60 (1.50-1.70) |
| `final` | 60 | 2 | 2.81M (2.75M-2.88M) | 151.9k (143.5k-160.3k) | 13.8 (13.2-14.4) | 4.5 (4-5) | 2.69 (2.62-2.76) |

For c1-skills, the 10 minute average length ratio was the best of any of the c1 skill runs. However, the teach facts was only at 0.83, while the longer lessons got 1.00 for teach facts. For the 30 and 60 minute runs of c1, the length ration was under 0.60 average, which per my rule means I will keep the results but consider it in the other results. Both runs of final had better length rations than the same length run of c1, but the 60 minute final run had a lower score for teach facts than the 10 minute final and 30 and 60 minute c1 runs. 

Final had good length rations for all runs, but c1 only had a good length ration for the 10 minute lesson. 

Cost per minute (tokens / minute):
- c1 10 minutes: 53.3k 
- c1 30 minutes: 33.8k
- c1 60 minutes: 28.6k
- final 10 minutes: 138.9k
- final 60 minutes: 56.4k

My hypothesis that final will grow faster as time increases was wrong. I believe this is from how many tokens are required to research and read files, so the tokens did not go up drastically as length went up and the ratio was much lower because the token usage is divided by estimated time, and the estimated time for the longer lessons is much higher. I was correct about final's tokens per minute being higher than c1's, but the results are skewed due to how low the length ration was for c1 30 and 60 minutes. The c1 60 minute length should be lower, but the lesson only being an estimated 53% of the requested length means that the tokens should have been divided by about twice as many minutes, which would have lowered it much more.

The results land in the contradicted row of section 4. c1 gained 0.17 from 10 to 60 minutes, and final lost 0.17 for a delta of 0.34, which the opposite of what I expected. This means that the 60 minute c1 got one more fact correct and the 60 minute final got one fact incorrect. However, due to there only being 2 runs of final, I cannot say that c1 is better. With more runs, the results could change so these results are not definite.

For the blind comparison, final won in every round (2/2 for 10 and 60 minutes). Final was clearly better than c1, and reading the lessons made it clear that everything added to the final version did improve the quality and readability of the lessons. 

Next, I would try to lower the cost in time and tokens for the teach job while maintaining quality. I would want a reader to take from this that these results show that c1 could be better, but due to the limited runs and blind comparison, these results could be skewed. Looking at the lessons shows the opposite of what the numbers say.

---

## 6. Amendments

Dated entries only, one per change, each saying what changed and why.
Leave this section as it is if nothing changed.

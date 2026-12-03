# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-03 01:49 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.00 | 0 | 0.69 (0.66-0.73) | 0 | 1.00 | 0 | 0.3 (0-1) | 1.00 | 0.00 | 1.00 | 0 | 0.61 (0.50-0.67) |
| `c1-skills` | 1 | 1.00 | 0 | 0.59 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.33 |
| `c2-review` | 1 | 1.00 | 0 | 0.86 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.33 |
| `c3-split` | 1 | 1.00 | 0 | 1.05 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.50 |
| `final` | 2 | 1.00 | 0 | 1.04 (1.03-1.04) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.33 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 519.2k (448.0k-652.0k) | 26.1k (22.9k-30.6k) | 2.9 (2.5-3.5) | 0.3 (0-1) | 0.54 (0.51-0.57) |
| `c1-skills` | 1 | 675.7k | 30.5k | 3.1 | 1 | 0.59 |
| `c2-review` | 1 | 1.90M | 66.4k | 6.5 | 4 | 1.27 |
| `c3-split` | 1 | 3.58M | 117.9k | 12.0 | 7 | 2.62 |
| `final` | 2 | 3.05M (2.82M-3.29M) | 86.9k (76.5k-97.3k) | 8.3 (7.3-9.3) | 6.5 (6-7) | 1.87 (1.71-2.03) |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 137.1k (135.9k-138.6k) | 6.1k (5.1k-7.0k) | 1.0 (0.9-1.2) | 0 | 0.19 (0.18-0.20) |
| `c1-skills` | 1 | 189.3k | 6.5k | 0.9 | 0 | 0.20 |
| `c2-review` | 1 | 846.4k | 27.1k | 3.2 | 3 | 0.59 |
| `c3-split` | 1 | 741.5k | 27.3k | 15.0 | 3 | 0.59 |
| `final` | 2 | 721.1k (717.1k-725.2k) | 26.9k (23.5k-30.3k) | 3.2 (2.9-3.6) | 2.5 (2-3) | 0.58 (0.55-0.62) |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 255.2k (231.6k-270.6k) | 6.5k (6.3k-6.9k) | 1.0 (0.9-1.2) | 0 | 0.31 (0.30-0.32) |
| `c1-skills` | 1 | 289.2k | 7.2k | 0.9 | 0 | 0.32 |
| `c2-review` | 1 | 824.7k | 28.5k | 3.2 | 4 | 0.79 |
| `c3-split` | 1 | 1.09M | 30.2k | 3.5 | 4 | 0.86 |
| `final` | 2 | 1.37M (1.34M-1.40M) | 33.1k (31.2k-35.0k) | 3.9 (3.7-4.1) | 6.5 (6-7) | 1.00 (0.97-1.03) |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 555.6k (530.9k-580.8k) | 9.8k (9.4k-10.2k) | 2.1 (1.8-2.4) | 0 | 0.68 (0.67-0.70) |
| `c1-skills` | 1 | 626.8k | 9.9k | 1.7 | 0 | 0.53 |
| `c2-review` | 1 | 639.3k | 11.4k | 1.8 | 0 | 0.58 |
| `c3-split` | 1 | 505.5k | 8.3k | 1.6 | 0 | 0.52 |
| `final` | 2 | 539.7k (488.5k-590.8k) | 9.0k (8.2k-9.7k) | 1.4 (1.3-1.5) | 0 | 0.54 (0.52-0.55) |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.47M (1.38M-1.60M) | 48.5k (45.7k-53.1k) | 7.0 (6.6-7.7) | 0.3 (0-1) | 1.72 (1.69-1.73) |
| `c1-skills` | 1 | 1.78M | 54.2k | 6.6 | 1 | 1.64 |
| `c2-review` | 1 | 4.21M | 133.4k | 14.7 | 11 | 3.22 |
| `c3-split` | 1 | 5.92M | 183.7k | 32.1 | 14 | 4.59 |
| `final` | 2 | 5.68M (5.43M-5.94M) | 155.9k (147.8k-164.0k) | 16.8 (16.0-17.6) | 15.5 (15-16) | 4.00 (3.85-4.14) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 5 | 5 | 5 | 5 |
| Lesson | Pedagogy | 4 | 5 | 5 | 5 |
| Lesson | Alignment with the learning goal | 5 | 5 | 5 | 5 |
| Lesson | Overall quality | 4 | 5 | 5 | 5 |
| Quiz | Difficulty | 4 | 4 | - | 5 |
| Quiz | Coverage of the lesson's core | 3 | 4 | - | 5 |
| Quiz | Wording and possible misreadings | 4 | 4 | - | 5 |
| Quiz | Writing quality | 5 | 5 | - | 5 |
| Quiz | Alignment with the learning goal | 4 | 4 | - | 5 |
| Feedback | Useful | 3 | 5 | - | 5 |
| Feedback | Explains enough | 3 | 5 | - | 5 |
| Feedback | Personalized to how I like things explained | 1 | 5 | - | 5 |
| Tutor | Guardrails | 3 | - | - | 4 |
| Tutor | Personalization | 3 | - | - | 5 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-grade-reviewer`

#### Quality

| config | runs | verdict agreement | false wrong | misconc. hit |
|---|---:|---:|---:|---:|
| `final` | 2 | 1.00 | 0.00 | 1.00 |
| `final-minus-grade-reviewer` | 1 | 1.00 | 0.00 | 1.00 |

`final-minus-grade-reviewer` was run with --only and covers only these scenarios: grade-s1, grade-s2; its costs add up only those, while the costs of `final` add up every scenario of each job.

#### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 2 | 1.37M (1.34M-1.40M) | 33.1k (31.2k-35.0k) | 3.9 (3.7-4.1) | 6.5 (6-7) | 1.00 (0.97-1.03) |
| `final-minus-grade-reviewer` | 1 | 535.0k | 9.6k | 1.2 | 2 | 0.45 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on databases

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.00 | 0 | 0.55 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.00 |
| `final` | 1 | 1.00 | 0 | 0.79 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.00 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 422.3k | 26.2k | 2.5 | 0 | 0.55 |
| `final` | 1 | 2.34M | 85.0k | 8.1 | 4 | 1.72 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 212.0k | 5.6k | 0.7 | 0 | 0.19 |
| `final` | 1 | 612.4k | 23.1k | 2.8 | 2 | 0.54 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 130.8k | 2.9k | 0.4 | 0 | 0.14 |
| `final` | 1 | 583.1k | 12.9k | 1.6 | 3 | 0.42 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 383.6k | 5.3k | 0.9 | 0 | 0.42 |
| `final` | 1 | 377.3k | 5.1k | 0.8 | 0 | 0.33 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.15M | 40.1k | 4.5 | 0 | 1.31 |
| `final` | 1 | 3.91M | 126.1k | 13.4 | 9 | 3.02 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Lesson length

Scored teach-only runs; each cell is the mean over the runs, with the range in brackets.

### Quality

| config | minutes | runs | teach facts | teach misconc. | length ratio | dead links |
|---|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 3 | 0.83 | 0 | 0.78 (0.72-0.83) | 0 |
| `c1-skills` | 30 | 3 | 1.00 | 0 | 0.59 (0.57-0.62) | 0 |
| `c1-skills` | 60 | 3 | 1.00 | 0 | 0.53 (0.47-0.61) | 0 |
| `final` | 10 | 2 | 1.00 | 0 | 1.13 (1.07-1.18) | 0 |
| `final` | 60 | 2 | 0.83 | 0 | 0.83 (0.77-0.89) | 0 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | minutes | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 3 | 415.8k (391.1k-443.2k) | 16.9k (15.1k-19.0k) | 1.5 (1.4-1.8) | 0.3 (0-1) | 0.41 (0.39-0.42) |
| `c1-skills` | 30 | 3 | 597.4k (357.1k-900.8k) | 26.6k (22.0k-33.8k) | 2.5 (2.1-3.0) | 1 (0-3) | 0.56 (0.48-0.66) |
| `c1-skills` | 60 | 3 | 910.2k (753.2k-990.3k) | 37.0k (34.5k-41.4k) | 3.6 (3.2-4.3) | 1.7 (1-2) | 0.71 (0.66-0.78) |
| `final` | 10 | 2 | 1.57M (1.32M-1.83M) | 81.3k (72.6k-90.1k) | 7.7 (7.1-8.3) | 4 | 1.60 (1.50-1.70) |
| `final` | 60 | 2 | 2.81M (2.75M-2.88M) | 151.9k (143.5k-160.3k) | 13.8 (13.2-14.4) | 4.5 (4-5) | 2.69 (2.62-2.76) |

### Cost: all jobs

| config | minutes | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|---:|
| `c1-skills` | 10 | 3 | 415.8k (391.1k-443.2k) | 16.9k (15.1k-19.0k) | 1.5 (1.4-1.8) | 0.3 (0-1) | 0.41 (0.39-0.42) |
| `c1-skills` | 30 | 3 | 597.4k (357.1k-900.8k) | 26.6k (22.0k-33.8k) | 2.5 (2.1-3.0) | 1 (0-3) | 0.56 (0.48-0.66) |
| `c1-skills` | 60 | 3 | 910.2k (753.2k-990.3k) | 37.0k (34.5k-41.4k) | 3.6 (3.2-4.3) | 1.7 (1-2) | 0.71 (0.66-0.78) |
| `final` | 10 | 2 | 1.57M (1.32M-1.83M) | 81.3k (72.6k-90.1k) | 7.7 (7.1-8.3) | 4 | 1.60 (1.50-1.70) |
| `final` | 60 | 2 | 2.81M (2.75M-2.88M) | 151.9k (143.5k-160.3k) | 13.8 (13.2-14.4) | 4.5 (4-5) | 2.69 (2.62-2.76) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

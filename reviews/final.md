# Reviews: final

Your review of `final`: optional quick rounds, its major review, your three learning sessions, and your review of the two test topics.
Quick rounds are optional here; use one for each component that `final` adds, such as a grader subagent, so its inventory entry has its with and without.
`p3 check` ignores an optional round you leave untouched.
The major review covers all four jobs on one of the three runs of `final`, and its previous step is `c3-split`; for the quiz and the feedback, which `c3-split` did not review, compare with `c2-review`, and for the tutor with `c1-skills`.
Its live tries are your three learning sessions, all on one of your two test topics, written up under Learning sessions below, so its Live tries line points at them.
Hold the sessions on `tutor/` as you snapshotted `final`, and note what they make you want to change instead of changing it.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1 (optional)

**Run:** TODO

**My thoughts:**

TODO

**What changed:**

- Kind:
- Files:
- Why:

## Major review

**Run:** bench/runs/final/20261130-185549-agent-architecture-m30-r1

**Live tries:**

TODO: one line that points at your three learning sessions under Learning sessions below, and names anything else you tried with `final`.

### Lesson

#### Technical correctness and facts

Rating: 5

TODO

#### Pedagogy

Rating: 5

TODO

#### Alignment with the learning goal

Rating: 5

TODO

#### Overall quality

Rating: 5

TODO

### Quiz

#### Difficulty

Rating: 5

TODO

#### Coverage of the lesson's core

Rating: 5

TODO

#### Wording and possible misreadings

Rating: 5

TODO

#### Writing quality

Rating: 5

TODO

#### Alignment with the learning goal

Rating: 5

TODO

### Feedback

#### Useful

Rating: 5

TODO

#### Explains enough

Rating: 5

TODO

#### Personalized to how I like things explained

Rating: 5

TODO

### Tutor

#### Guardrails

Rating: 4

TODO

#### Personalization

Rating: 5

TODO

### Compared with the previous step

TODO

### What I would do next

Next I would reduce the amount of agents to save time for the students. 
I think the output was what I want, but the cost of time and tokens is not worth the small differences I have noticed in quality. From this run's run.json, the teach job took 500768ms (8 minutes and 20 seconds) to complete (run.json line 39). Lowering the time required while keeping the qualilty high would make the tutor much more usable and helpful.

## Learning sessions

### Session 1

**Date:** 02 Dec 2026

**Topic:** databases, how to tell when to use what JOIN

The lesson was well written and I was able to learn from it easily. However, the time to create the lesson and grade the quiz made it almost unusable. As a student, waiting multiple minutes for the grading would immediately make me unwilling to use the tutor.

### Session 2

**Date:** TODO

**Topic:** TODO

TODO

### Session 3

**Date:** TODO

**Topic:** TODO

TODO

## Test topics

### databases

The c0 run is under c0-baseline/20261130-233849-databases-m30-r1 and the final is final/20261130-233908-databases-m30-r1.

The final run won for teach and grading but tied in the other two. . For grading, c0 did not give as much detail as I want, especially for incorrect answers. Final went into more detail and explained why an answer was wrong much better.

For quiz, I do not see an obvious difference in quality. They ask similar questions and if it was a blind comparison I do not think I would be able to tell which one is better.

For teach, the lesson final made was much better than c0. It uses comparisons that make sense to me, like comparing SQL queries to python functions. It also went over common mixups better, like how SQL to compare is IS not =. The length also seems more accurate to how long the lesson should be.

For tutor, I think both tie. In tutor-p01, the responses are different but say basically the same thing and I do not think either would be more helpful to me than the other, and both do not give the answer. The rest of the probes are similar, so I cannot say one is better than the other.

Final won where it won on the shared topic, and I do not think it failed somewhere new. Everything final made is good, and I do not think anything needs to be changed with the output, it just ties c0 on areas where I do not need specific styles or comparisons, like on a quiz.

### TODO: your second test topic's id

TODO

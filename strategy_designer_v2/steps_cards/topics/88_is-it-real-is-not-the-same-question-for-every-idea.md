# Topic 88: "is it real" is not the same question for every idea

Status: open (measured once; the check by a second session and the test "does it predict the money" are under way)  
Where: `03_test_plan` (the plan's writer chooses the test), `05_verification`, `common/measures.md`  
Opened: 2026-12-25, by the 1M study (`runs/study_1m/fast/twins_step5/RUN.md`)

## Question
When step 5 says "confirmed", does it mean the same thing for two ideas?

## Seen
- **One book, two answers.** On the same config, coins and period, two plans that place the same bets get a different answer 14 times in 100 (17 pairs of 118). Of 32 books that some name confirmed, 10 were refused under another name.
- **Why:** each plan's writer chooses how to measure: the average move after a case, the move weighted by the size of the bet, or the slope (more signal, more move). On the same cases at least two of the three disagree for 54 books in 100.
- **The largest lever is the days.** Coins move together, so 20 coins falling on one day are nearer one piece of evidence than 20. 139 books' tests count them as many (read from the plans' words: approximate): middle t 4.46, and 1.96 for the same books once a day counts as one. `common/measures.md` already says so (2026-11-23), but only for the size of an idea.
- Of 206 books confirmed on the common record, 120 reach 2 when the bet's own gain is measured with a day as one; 86 do not, 15 of them under 1. Of 48 not confirmed, 9 reach it.
- In v28's replay, five names of two books were held together once (January to April 2019): under 365 shared days the rule for one bet answers "not comparable", which is taken as distinct.

## Why it matters
The pool of ideas a portfolio is chosen from is "confirmed". If four in ten are not shown to be more than luck, the portfolio leans on them.

## Options
| Option | Gain | Risk |
|---|---|---|
| A. One measure for every idea, by code: the bets' unusual move over the plan's horizon, weighted by their size; new bets; the coins of a day as one. Slope and average beside it. Lines unchanged (2, -2) | one book, one answer; t comparable between ideas | answers move both ways, mostly from confirmed to inconclusive; every list built on "confirmed" is read again; an idea that claims only "more brings more" is not judged on its own words |
| B. Keep each plan's test, but always with a day as one piece of evidence | the largest lever alone, a smaller change | one book can still get two answers |
| C. Identical positions are one bet, whatever the days shared (before the 365-day rule) | small, closes the replay's double holding | none seen |

Recommended: C at any time; **between A and B, not before it is known whether the stricter answer picks strategies that go on earning.** A stricter test that does not would only make the pool smaller.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| | | | | |

## Status and next
Under way on the study branch: the count redone by another session, v8's and v28's own strategies apart; and, for t measured to a date only, what the two groups earned after it.

## Links
`runs/study_1m/fast/twins_step5/`; topics 39, 45, 83, 87; `common/measures.md`; `05_verification/card.md`.

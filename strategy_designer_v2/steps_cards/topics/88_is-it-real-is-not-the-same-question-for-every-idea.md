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
- Of 208 books confirmed on the common record, **75 to 111 do not reach 2 when a day counts as one** (two sessions, own code each; `checkerc/STEP5_DAYS.md`). 58 fail in every way tried, 77 pass in every way, 73 depend on how the bets are counted. The first count (88) read the bets on one start of a fixed grid, which alone moves 97 of 159 books across the line: do not use its list.
- In v28's replay, five names of two books were held together once (January to April 2019): under 365 shared days the rule for one bet answers "not comparable", which is taken as distinct.
- **Does the stricter answer pick what goes on earning? Not shown** (2026-12-25, `twins_step5/later/RUN.md`): from t to the end of 2021, the strict group's later Sharpe less that of the group passing only its own test: -0.08 (0.15) or +0.08 (0.13), by the way bets are counted. The kept books cannot settle it (a weak one had to be strong later to be kept); 100 plans drawn at random, refused ones in, are being run. Under 2 in every way tried: 1 of v8's 15 and 5 of v28's 36: not sure alone, not refuted.
- **On 100 plans drawn at random, refused ones in** (2026-12-25, finding 85, checked by a second session that had not seen the figures): books "confirmed" at the end of 2021 earned no more after than the others (-0.29 of Sharpe, error 0.29). The stricter t is a small link at best (+0.24, 0.10), the plan's own +0.15 (0.09); the past Sharpe +0.59 (0.22). A lead: the t may say something on ideas from a brief (14 books only), nothing on patterns seen in a record or on children, which were born on the years they are judged on: their mean t to 2021 is 1.5 to 1.8, the briefs' 0.05. **Settled on 80 briefs (finding 92, checked blind):** the stricter t ranks what follows, 0.35 (0.13), on the line of what was asked; the plan's own t 0.11 (0.13); neither finds a winner after cost.

## Why it matters
The pool of ideas a portfolio is chosen from is "confirmed". If four in ten are not shown to be more than luck, the portfolio leans on them.

## Options
| Option | Gain | Risk |
|---|---|---|
| A. One measure for every idea, by code: the bets' unusual move over the plan's horizon, weighted by their size, one figure a day (each day, the gain beyond the coin's drift of the bets still open, all coins together: no grid, nothing dropped, nothing counted twice). To choose: every bar with a forecast (75 of 208 under 2) or new bets only (111). Slope and average beside it. Lines unchanged (2, -2) | one book, one answer; t comparable between ideas | answers move both ways, mostly from confirmed to inconclusive; every list built on "confirmed" is read again; an idea that claims only "more brings more" is not judged on its own words |
| B. Keep each plan's test, but always with a day as one piece of evidence | the largest lever alone, a smaller change | one book can still get two answers |
| C. Identical positions are one bet, whatever the days shared (before the 365-day rule) | small, closes the replay's double holding | none seen |

Recommended: C at any time; **between A and B, not before it is known whether the stricter answer picks strategies that go on earning.** A stricter test that does not would only make the pool smaller.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| | | | | |

## Status and next
Measured (2026-12-25). **Recommended to the operator: C now (identical positions are one bet). A as a way to ask every idea the same question, not as a way to earn more: nothing measured says it keeps better strategies, and it would send 75 to 111 of 208 "confirmed" to "inconclusive".** What did say something of the money that follows, in three samples, is the past Sharpe (findings 85, 92), which step 6 already reads. Waiting for the operator's word.

## Links
`runs/study_1m/fast/twins_step5/`; topics 39, 45, 83, 87; `common/measures.md`; `05_verification/card.md`.

# Topic 58: judging a regime specialist on the days of its regime

Status: built and proven (option A approved by the operator, 2026-11-30; built on branch `a18-step6-regime-days`; proof in `../runs/A18_BUILD_RUN.md`, "Reading", 2026-11-30: N1, N2, R1 and H1 held); in step 6 (`../06_profitability/card.md`, "On the days of its regime")  
Where: step 6 (`../06_profitability/`), the shared measures (`../common/measures.md`), the regime (`../common/regime.md`)  
Opened: 2026-11-30, by the operator, from the regime retest's reading ("mean daily return on active days is not so
trustful: we could use leverage if the standard deviation and drawdown are lowered as well. This was not raised
because it was non blocking until then, but now"); "yes write the card"

## Question
**Is a strategy written for one regime good in that regime?** That is what its idea claims, and what step 6 should
answer. Whether the whole earns all year is the portfolio's question.

## Seen
**1. How step 6 computes its six checks today** (read in `06_profitability/helper/check_profitability.py`). A book is
the mean of its coins' daily returns; a day a coin holds nothing counts as a return of 0.
| Check | Bar | Computed over | Falls when the strategy is idle more often? |
|---|---|---|---|
| Sharpe | above 0 | every day of every window | yes |
| Sharpe minus holding's Sharpe | above 0 | every day; holding is held every day | yes |
| Lowest Sharpe, one window left out | above 0 | every day of the other windows | yes |
| Calmar (yearly return over the deepest fall) | above 0.75 | every calendar day | yes, the most |
| Trades per day | at least 0.01 | every day | yes |
| Mean daily return, on days in a position | at least 5 bps | the days in a position only | no; but it scales with the size of the position |

**2. The regime retest** (`../runs/REGIME_RETEST_RUN.md`, 466 ideas, the same idea under the old and the new rule):
- 28 books paid under the old rule and not under the new one. **21 of the 28 fail Calmar alone**; 3 fail Calmar and
  Sharpe against holding; 3 fail five checks (the book turned bad); 1 trades too seldom.
- Their medians, before → after: trades per day 0.070 → 0.038; Sharpe 1.02 → 0.75; Calmar 0.85 → 0.49; mean daily
  return in a position 21 → 13 bps.
- A book as good on its active days and active half as often would show about Calmar 0.43 and Sharpe 0.72 (Calmar
  moves with the share of active days, Sharpe with its square root). An estimate: the share of days in a position was
  not kept in the night's files; "trades per day" stands in for it.
- The 8 books that pay only under the new rule all failed Calmar before (0.17 to 0.55) and pass it now (0.75 to 1.18).
- So the Calmar bar decides almost alone, and it moves with how often a book is allowed to act, which is the regime's
  rule, not the idea's quality. The quality fell too (21 → 13 bps): both are in the result, and today's checks cannot
  tell them apart.

**3. Two facts about the measures:**
- Sharpe and Calmar are ratios: a larger position raises the return, the swings and the fall together, and leaves both
  where they were. Leverage does not repair them; time out of the market is what lowers them.
- The mean daily return on days in a position is the one check that changes with the size of the position: its bar
  of 5 bps is not a fixed quantity.

**4. The portfolio already handles idle time:** it shares its money between boxes, and its weights add up to more than 1
(1.87 in v6). It is judged on every calendar day (`../orchestration/combine/card.md`).

## Why it matters
A regime specialist is idle outside its regime by design. Judged on the whole calendar, it is marked down for doing
what its idea says; the stricter and more stable the regime, the more it is marked down. Good specialists are dropped
before the portfolio, the one place where idle time is filled, ever sees them.

## The proposal
**Two levels, each with its own days.**
| Level | The question | The days counted |
|---|---|---|
| The strategy (step 6) | is it good where its idea says it acts? | **the days of its regime** |
| The portfolio (combine) | does the whole earn all year? | every calendar day, as today |

**The days of a strategy's regime** (to add to `common/regime.md` and `common/measures.md` before any formula uses it):
for each coin, the days the coin is in the regime the idea names, by the workflow's rule, whether the strategy holds a
position that day or not. An idea that names no regime: every day (nothing changes for it). One rule for every case.

**What changes in step 6:**
| Check | Today | Proposed |
|---|---|---|
| Sharpe; Sharpe minus holding's; lowest Sharpe with one window left out | every day | the days of the regime; holding is held on the same days |
| Calmar | yearly return over every calendar day | the yearly return counted per year spent in the regime; the deepest fall on the same days chained |
| Trades per day | every day | per day of the regime |
| Mean daily return on days in a position | a bar at 5 bps | kept as information, no longer a bar (it scales with the size of the position) |
| New, as information | | the share of the coins' days that are days of the regime; the number of separate periods |
The bars themselves (0, 0.75, 0.01) are not changed by this card.

## Open points, each with the designer's recommendation
| Point | Recommendation | Why |
|---|---|---|
| A book mixes coins that are in different regimes on the same day. Which coins make the day's return? | the coins in the regime that day (their mean); a day with none is not a day of the book | the book then answers the question asked, coin by coin |
| Calmar's fall is read on days that are not next to each other (regime periods chained end to end) | accept it, say it in `measures.md` | a specialist's money is elsewhere between its periods; the portfolio's fall stays on calendar days |
| "Sharpe minus holding's" in a falling regime: holding loses there, so the bar is easy to pass | keep the check as it is, and read it by regime in the first run | not to change two things at once; the first run shows whether it still separates anything |
| How many separate periods a regime was seen in | **no special case** (the operator, 2026-11-30: "very few" is not a definition; standardization without edge-case deviation). One rule for every result: step 6 always shows the number of separate periods of the regime in the record (a period: consecutive days of one coin in the regime) and the share of the coins' days they make. No bar, no wording such as "few". | seen on the 25 coins since 2016: each of the six combined regimes has 102 to 222 periods of 10 days or more (`../runs/REGIME_PICTURE_RUN.md`, third round), so no rare case exists to define today |
| The 5 bps bar | information only | the operator's point: it can be raised by leverage alone |

## Options
| Option | Gain | Risk |
|---|---|---|
| A. As proposed: step 6 on the days of the regime, the portfolio on the calendar | a specialist is judged on its idea; the old and the new regime rule can be compared fairly | more books pass step 6; the portfolio step must then do the sorting (it has rules for it); stored results are not comparable with new ones without a rerun |
| B. Keep step 6, lower the Calmar bar for specialists | small change | a special case per kind of idea, a bar chosen from results: against "one rule, not a patch" |
| C. Keep everything; let the portfolio step take books that fail step 6 | no change to step 6 | step 6 stops meaning anything for a specialist; A17 measured that admitting by the common record alone was worse |
Recommended: **A**. It is the definition already written in `common/regime.md` ("an idea is judged inside its regime"),
applied to step 6.

## What it needs, and its proof
- The regime's states per coin and day in every backtest record: the B23 build (`common/regime.py`, the regime's
  measures written by step 4), on branch `b23-regime-build`, not merged.
- Proof, on fixed inputs: (1) an idea that names no regime gives the same step 6 result as today, file by file;
  (2) the 466 ideas of the retest read by the new step 6 under the old and under the new rule (their backtests are to
  rerun: the night's records were not kept), with the count of books that pay in each; (3) the portfolio rebuilt from
  the books that pass, compared with v6 on calendar days.
- Effort: step 6's calculation and its card, two definitions in `common/`, the reruns (engine time, no model call in
  the measure; the sessions that drive them cost tokens: about 21 USD for the night's 24 sessions).

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| 2026-11-30 | Option A: step 6 judges a strategy on the days of its regime, the portfolio stays on calendar days; the 5 bps mean daily return becomes information; the four other open points as recommended | the operator ("Rest is ok") | a regime specialist is idle outside its regime by design | B (a lower Calmar bar for specialists: a special case); C (let the portfolio take books that fail step 6: A17 measured it worse) |
| 2026-11-30 | The number of a regime's periods: always shown, for every result; no "few" case, no bar | the operator ("should be concretely defined on what means very few. Otherwise I would favor standardization without edge case deviation") | one rule for every case | a threshold (none is needed: no regime is rare on the data) |

## Status and next
Approved; to build after the merge of the B23 build
(next steps B23).

**The portfolio's weights, explained (2026-11-30, from the build's `runs/b23_build/portfolio_new_boxes.json`):** a book's
weight is 1 over the number of books in its most crowded box (`orchestration/combine`, rule 5). With the old boxes the
most crowded box held 7 of the 11 books (rising agitated, long): weights 0.14 to 0.25, adding to 1.87. With the new
boxes 9 of the 11 are present in one box (falling calm, long; falling calm is the largest regime, 22 % of days): 9
weights of 0.11 and 2 of 0.17, adding to 1.33. Less money at work: the yearly return and the worst fall both fall by
about a quarter, the Sharpe stays (1.91, 1.90). The rule did what it says; nothing is broken.

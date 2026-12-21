# The path from a strategy to live: five stages, one question each

(Shared definition, `../HOW_WE_DESIGN_A_CARD.md`; no model call, so no prompt, model or variant sections. **Status:
proposal, 2026-12-21, for the operator; nothing built, nothing in force.** Asked by the operator: "We need a standard,
clear, logical process for testing from portfolio creation to go-live"; "Ensure that each answer a clear business
question, each have clear decision output possitibility and associated metrics or written decision logic. Build it in a
card before implementation." Tested on v27, v24 and v8: `../runs/PATH_TO_LIVE_TEST_RUN.md`.)

## Business objective, one question
**How does a strategy the research found reach real money, each question asked once, at the moment its answer can still
change something?**
Why: on 2026-12-21 v27 was chosen, then found unable to start on the bot. "Can it be traded?" had been asked after "is
it good?", so a check of the bot reopened the choice of the portfolio.

## The words
| Word | Meaning |
|---|---|
| **Strategy** | one idea's tested settings, a candidate of the register (`data_use.md`) |
| **Version** | a set of strategies with their weights, built by the rules; frozen once built |
| **Live version** | the version the bot trades today (v8) |
| **As traded live** | the live coins, the account's money, whole units, measured costs, and the size that gives the same accepted fall (`change.md`, "the frame") |
| **Unused days** | the days after the last research window (since 2026-09-01): no rule and no choice read them |

## The path
| Stage | The business question | What is judged | The possible answers |
|---|---|---|---|
| **1. Entry** | Is this strategy worth money, and could our bot trade it? | one strategy | **ENTERS** / **STAYS OUT** |
| **2. Build** | Which of them do we hold, and how much of each? | all that entered | **NEW VERSION** / **NO NEW VERSION** |
| **3. Choice** | Would it have earned more than what we trade now, for the same risk? | the new version against the live one | **BETTER** / **KEEP LIVE** |
| **4. Final test** | On days nobody used, does it still behave as its past says? | the new version alone | **CONFIRMED** / **REJECTED** / **TOO EARLY** |
| **5. Go-live** | Does our bot, on our machine, do what the backtest says? | the bot | **READY** / **REPAIR** |
| **The switch** | Do we change now? | - | the operator: **SWITCH** / **NOT NOW** |

**Three rules hold it together**
1. **A stage judges one thing and can change only that thing.** Stage 5 judges the bot: it never sends a version back.
2. **After stage 4 the version is closed.** A portfolio fault found later means stage 1 lacks a check: the check is added
   to stage 1, for every strategy, and a new version starts again from there. No test is added at the end.
3. **The next stage starts only on the answer in bold that leads to it** (ENTERS, NEW VERSION, BETTER, CONFIRMED, READY, SWITCH).

## Stage 1. Entry
Each check is yes or no. All yes: **ENTERS**. One no: **STAYS OUT**, the check named; asked again when its cause changes.
| Check | Metric | Passes when | Today |
|---|---|---|---|
| It is real | step 5 on its common record | confirmed | in force (combine, rule 2) |
| It pays | step 6 on its own run | paying, or failing on the Calmar alone | in force (rule 2) |
| It does not lose where it trades | t of its return in each of its boxes | above -2 in every box | in force (rule 2) |
| Its data exists live | the data it reads beyond its coin's prices | the bot fetches each one | **missing** |
| Its history exists live | the days it needs before its first decision (2 x `required_bars`) | at most the history, on the live exchange, of the youngest live coin | **missing** |
The two missing checks read a config and dates, no result: no backtest, about a minute for all candidates.

## Stage 2. Build
The standard rules only (`../orchestration/combine/card.md`: distinct bets, the largest set, equal risk), then the size
from the accepted fall (`sizing.md`). **No performance is read to choose.** The list of strategies that entered, or the rules,
changed: **NEW VERSION**. Otherwise **NO NEW VERSION**. No strategy is ever added or removed by hand.

## Stage 3. Choice
**Before it answers:** every strategy of both versions has a backtest on every live coin (0 strategy-coin pairs missing).
The missing ones are run first; a poor result on a coin removes nothing. Why here and not in stage 1: only the strategies held
need them, and they decide nothing about who enters.
| Metric | BETTER when | Why |
|---|---|---|
| Return a year, both as traded live, all years | higher than the live version | the money earned at the risk accepted |
| The same, from 2022 | higher too | the older years were easier: a version that wins only there is not better today |
Both higher: **BETTER**. Otherwise, a tie included: **KEEP LIVE**. The two lines are the change judge's rule, already in force
(`change.md`, "The judge"). Shown, deciding nothing: worst fall, Sharpe with its error, each year, the unused days.
**Its limit, said each time:** both versions were built from research that read these years, a newer one from more research; the
comparison flatters the newer. That is what stage 4 is for.

## Stage 4. Final test
| Metric | Rule |
|---|---|
| Number of unused days | under 60: **TOO EARLY** (the forward record's own minimum) |
| The version's return over the unused days | at or above the worst 10 % of its own past stretches of the same length: **CONFIRMED**; below: **REJECTED** |
Same coins and same size for the past and the unused days. Shown, deciding nothing: holding the coins, the live version.
- **Why not "it must beat holding the coins":** measured, v8 and v27 were each below holding in about half of their own past
  110-day stretches: in a strong rise, a portfolio in the market for a fifth of its money cannot follow. It would reject good versions.
- **Why not "it must beat the live version":** that is stage 3's question; v8 leads v27 in 26 % of past 110-day stretches.
- **What it can see, measured:** at 110 days it wrongly rejects a sound version 1 time in 10 (nearly 1 in 5 in years like 2022 to
  2026) and catches a version whose edge is gone about 1 time in 2. It is an alarm, not a proof; it sharpens with time (v27 at 365 days: 8 in 10).
- **The same days twice:** a version rebuilt for a reason other than its result on these days (a stage 1 check) is read on them
  again. A version REJECTED is not adjusted and tried again: that would be a search.
- **Unused coins** (`data_use.md`, step 12): none left today (topic 79). When a new group exists, its rule is added here.

## Stage 5. Go-live
All met: **READY**. One not met: **REPAIR**, the fault named; the bot, its settings or the machine is repaired and the check run again.
| Check | Metric | Passes when | Where |
|---|---|---|---|
| The same decisions | records identical to the backtest engine's | every strategy on every coin, 100 % | P1, `live_preparation/02_backtest_mode.md`, `05_mock_paper_trading.md` |
| The right positions | largest gap between a position and its target | half a unit; more only where the order would be under Kraken's minimum | P2, the same |
| The same money | the account's return against the backtest's on the same days | within 0.01 % a day and 0.5 point in total | P3, `02_mock_mode.md` |
| On time | the time from the hour to the decision | at most 60 seconds, 0 hours missing | `04_hosting.md` |
| The machine holds | the bot's highest memory on all coins, the nightly check with it | at most 3 GB of the host's 4 GB (**proposed**: no limit is written today) | to measure |
The rehearsal's profit is shown and judges nothing: stage 4 has answered.

## The switch
The operator decides on one page: what changes for the money and what does not, the positions that will close and which return
only on a new signal, the fees expected. **SWITCH**: one restart. The next day the first orders, the positions against their targets and
the first nightly check (100 % identical) are read: a fault is a **REPAIR** (stage 5), or the operator goes back to the previous version.

## Outside the path
- **Which building rule is better?** (the walk-forward judge) is asked only when the rules are to change, before stage 2.
- **Is the live version still earning as expected?** (weekly report, the money review at about 3 months): no written rule today; open.

## What is to build, if adopted
| # | What | Where |
|---|---|---|
| 1 | Stage 1's two missing checks, for every candidate | `../orchestration/combine/helper/update.py` (`candidates`) |
| 2 | Stage 3's missing backtests, then the comparison as one tool | `../orchestration/common_record/`; `../runs/v8_against_v27/compare.py` made a tool |
| 3 | Stage 4's rule | `../orchestration/forward_record/` |
| 4 | One record per version with its five answers | the version's folder |
| 5 | This card in place of the texts that now say something else | `combine/card.md` ("Which version trades", steps 11 and 12), `data_use.md`, `live_preparation/00_plan.md`, `06_live.md` L8 |

## Done when
The operator adopts it; v28 passes each stage once, in order, with its five answers written.

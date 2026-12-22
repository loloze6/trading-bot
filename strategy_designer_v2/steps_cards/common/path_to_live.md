# The path from a strategy to live: five stages, one question each

(Shared definition, `../HOW_WE_DESIGN_A_CARD.md`; no model call, so no prompt, model or variant sections. **Status:
proposal, second draft 2026-12-22, for the operator; nothing built, nothing in force.** Asked by the operator: "We need a
standard, clear, logical process for testing from portfolio creation to go-live"; each stage with "a clear business question",
"clear decision output" and its metrics; then "the testing process (dates sample, coin used, fixed/dynamic?)". Tested on v27, v24
and v8: `../runs/PATH_TO_LIVE_TEST_RUN.md`; reviewed by another session: `../runs/PATH_TO_LIVE_REVIEW_RUN.md` (its eight points are in this draft).)

## Business objective, one question
**How does a strategy the research found reach real money, each question asked once, at the moment its answer can still
change something?**
Why: on 2026-12-21 v27 was chosen, then found unable to start on the bot. "Can it be traded?" had been asked after "is
it good?", so a check of the bot reopened the choice of the portfolio.

## The words
| Word | Meaning |
|---|---|
| **Strategy** | one idea's tested settings, a candidate of the register (`data_use.md`) |
| **Version** | a set of strategies with their weights and size, built by the rules; frozen once built |
| **Live version** | the version the bot trades today (v8) |
| **The live setting** | the coins traded, the account's money, the accepted fall: today 24 coins, 538 USD, 40 % (sized for 20 %) |
| **The research years** | 2016-01-01 to the end of the last 4-month window the research read (today 32 windows, to 2026-08-31) |
| **The unused days** | a version's own: from the day after the last day read by any of its strategies' research or by its build, to yesterday (v27: from 2026-09-01) |
| **The replay without hindsight** | the version's rule played over 2018 to 2026, each 4 months by a portfolio built only from the results before them (`../orchestration/portfolio_rule_judge/`, `honest.daily.csv.gz`) |

## Before stage 1: the live setting
The operator sets it. It is an input, not a test: which coins, how much money, which fall. **It does not change between stage 1 and stage 5**; a
change of the coins or the accepted fall starts the path again.

## The path
| Stage | The business question | What is judged | The possible answers |
|---|---|---|---|
| **1. Entry** | Is this strategy worth money, and could our bot trade it? | one strategy | **ENTERS** / **STAYS OUT** |
| **2. Build** | Which of them do we hold, and how much of each? | all that entered | **NEW VERSION** / **NO NEW VERSION** |
| **3. Choice** | Would it have earned more than what we trade now, for the same risk? | the new version against the live one | **BETTER** / **KEEP LIVE** |
| **4. Final test** | On days nobody used, does it still behave as its past says? | the new version alone | **CONFIRMED** / **REJECTED** / **TOO EARLY** |
| **5. Go-live** | Does our bot, on our machine, do what the backtest says? | the bot | **READY** / **REPAIR** |
| **The switch** | Do we change now? | - | the operator: **SWITCH** / **NOT NOW** |

1. **A stage judges one thing and can change only that thing.** The next stage starts only on the answer that leads to it.
2. **After stage 4 the version is closed; stage 5 repairs the bot.** One exception, said openly: a fault of a kind never seen before can
   still appear. Then its check is added to stage 1 for every strategy and a new version starts again; no test is added at the end. To
   make it rare, the bot loads the version right after the build (stage 2), before anyone compares results.

## The test data of each stage
| Stage | Dates | Do the dates move? | Coins | Do the coins move? |
|---|---|---|---|---|
| 1, real and pays | the research years, in 4-month windows; "real" must also hold from 2022 alone | **grow** by one window when it has ended and a new run starts | the run's **12 coins, drawn at random**, one per category; then "real" and "does not lose" on the **25 research coins** | drawn again for each run, fixed inside it; the 25: fixed until their list is changed |
| 1, tradable | none (a config and dates) | - | the live coins | fixed by the live setting |
| 2 | the research years; then the bot loads the version on today's candles | as stage 1 | the 25 research coins; the loading on the live coins | fixed |
| 3 | the research years, each coin from its first usable window; the same days for both versions | as stage 1 | the **live coins**, the same for both versions | fixed by the live setting |
| 4 | the version's **unused days** | the start is **fixed** for a version, the end **moves every day** | the **25 research coins**: the past it is compared with was measured there | fixed |
| 5, backtest check | four past windows (2024-09 to 2025-12) | fixed | the live coins with hourly prices | fixed |
| 5, rehearsal | from 2026-09-01 to the day before the run, on Kraken's own candles | the end moves with the day of the run | the live coins | fixed |
**When a new window ends (the next on 2026-12-31),** new research may read it. A version built before keeps its own unused days; a version
built with research that read that window has unused days only from the day after it, so it is TOO EARLY for 60 days.

## Stage 1. Entry
Each check is yes or no. All yes: **ENTERS**. One no: **STAYS OUT**, the check named; asked again when its cause changes.
| Check | Metric | ENTERS when | STAYS OUT when | Today |
|---|---|---|---|---|
| It is real | step 5: the plan's own test (typically t of the effect), on the run's 12 coins and again on the 25 | confirmed (typically t at least 2), the same direction from 2022 | not confirmed on either | in force |
| It pays | step 6, on the run's 12 coins: Sharpe; Sharpe minus holding's; lowest Sharpe with one window left out; Calmar; trades a day | above 0; above 0; above 0; above 0.75 (the only one it may fail); at least 0.01 | any other fails | in force |
| It does not lose where it trades | t of its return in each market type it trades, 25 coins | above -2 in every one | -2 or below in one | in force |
| Its data exists live | the data it reads beyond its coin's prices | the bot fetches each one | one is not fetched | **missing** |
| Its history exists live | the days needed before its first decision (2 x `required_bars`) | at most the **unbroken** history on Kraken Futures of the youngest live coin (SHIB: 1,300 days on 2026-12-21) | more | **missing** |

## Stage 2. Build
The standard rules only (`../orchestration/combine/card.md`): two strategies moving together (correlation 0.6 or more over at least 365 shared days) are
one bet; the largest set of different bets; the same share of risk each; the size from the accepted fall (`sizing.md`). **No return is read to choose.**
Then the bot loads it and warms up on every live coin (measured: 24 minutes for v27 without 022-04).
| Answer | When |
|---|---|
| **NEW VERSION** | the strategies held or their weights differ from the last version's, and the bot loads and warms up all of it |
| **NO NEW VERSION** | the same strategies and weights (so were 6 of the last 10 versions) |
A strategy the bot cannot load: stage 1 lacked a check; it is added, and the version is built again. No strategy is added or removed by hand.

## Stage 3. Choice
**Before it answers:** 0 strategy-coin backtests missing for both versions; the size measured on the live coins too. A poor result on a coin removes
nothing. Both versions as traded live: whole units, measured costs, each sized for the same accepted fall.
| Metric | **BETTER** | **KEEP LIVE** |
|---|---|---|
| Return a year, all research years | higher than the live version's | equal or lower |
| Return a year, from 2022 | higher too | equal or lower |
BETTER needs both. Shown, deciding nothing: worst fall, Sharpe with its error, each year, the unused days.
**Its limits, said each time:** two versions truly equal are answered BETTER 35 % of the time (a wrong switch between equals costs little); both were built from
research that read these years, the newer from more of it: the comparison flatters the newer.

## Stage 4. Final test
| Metric | **TOO EARLY** | **CONFIRMED** | **REJECTED** |
|---|---|---|---|
| Number of unused days | under 60 | 60 or more | 60 or more |
| Return over them, against the worst 10 % of all stretches of the same length in the replay without hindsight, at the version's own daily swing | - | at or above | below |
Shown, deciding nothing: holding the coins, the live version.
- **Why the replay and not the version's own past:** its strategies were chosen on that past, which looks too good: a bar read there rejects sound versions 1 time in 5.
- **What it can see, measured at 110 days:** it rejects a sound version 1 time in 10, and catches one whose edge is gone about 1 time in 3 (36 %). An alarm, not a proof.
- **Why not "above holding the coins":** v8 and v27 were each below holding in about half of their own past 110-day stretches.
- **Why not "above the live version":** that is stage 3's question.
- **The same days twice:** a version rebuilt for another reason than its result on these days is read on them again, and its answer says so. A REJECTED version is
  not adjusted and tried again. The days from 2026-09-01 are not blind for the next version: v8, v24 and v27 were compared on them on 2026-12-21.
- **Unused coins:** none left today (topic 79).

## Stage 5. Go-live
| Check | Metric | **READY** | **REPAIR** | Where |
|---|---|---|---|---|
| The same decisions | records identical to the backtest engine's, every strategy on every coin | 100 % | one differs | P1, `live_preparation/02_backtest_mode.md`, `05_mock_paper_trading.md` |
| The right positions | largest gap between position and target | half a unit; more only where the order would be under Kraken's minimum | more | P2 |
| The same money | the account's return against the backtest's on the same days | within 0.01 % a day and 0.5 point in total | outside | P3, `02_mock_mode.md` |
| On time | from the hour to the decision; hours missing | at most 60 s; 0 | more | `04_hosting.md` |
| The machine holds | the highest memory, the bot and the nightly check together | at most 3 GB of the host's 4 | more | proposed; measured off the host: the bot 1.46 GB for 36 strategies on 24 coins, v8's nightly check 0.92 |
READY needs all. A REPAIR names the fault; the bot, its settings or the machine is repaired and the check run again. The rehearsal's profit is shown and judges nothing.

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
| 2 | Stage 2: no version when nothing held changed; the bot's loading | `update.py`; `trading-bot/live/` read only |
| 3 | Stage 3's missing backtests (the hourly prices of XLM, SOL, UNI, LINK, SHIB filled first), then the comparison as one tool | `../orchestration/common_record/`; `../runs/v8_against_v27/compare.py` made a tool |
| 4 | Stage 4's rule, its bar read in the replay without hindsight | `../orchestration/forward_record/` |
| 5 | One record per version with its answers | the version's folder |
| 6 | This card in place of the texts that now say something else | `combine/card.md` ("Which version trades", steps 11 and 12), `data_use.md`, `live_preparation/00_plan.md`, `06_live.md` L8 |

## Done when
The operator adopts it; the next version passes each stage once, in order, with its answers written.

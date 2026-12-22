# The path from a strategy to live: five tests, one question each

(Shared definition, `../HOW_WE_DESIGN_A_CARD.md`; no model call, so no prompt, model or variant sections. **Status:
proposal, fourth draft 2026-12-22, for the operator; nothing built, nothing in force.** Asked by the operator: "We need a
standard, clear, logical process for testing from portfolio creation to go-live"; each stage with "a clear business question",
"clear decision output" and its metrics; then "the testing process (dates sample, coin used, fixed/dynamic?)". Tested on v27, v24
and v8: `../runs/PATH_TO_LIVE_TEST_RUN.md`; reviewed by another session: `../runs/PATH_TO_LIVE_REVIEW_RUN.md` (its eight points are in this draft).
Third draft, the operator: "You have a test allowing to identify if a strategy can be a candidate and a test allowing to know if the new portfolio is a
candidate": the build is an action, not a test; the portfolio's own test was missing. Fourth: "Consider coins can change so make
it dynamic. Also some answer criteria are not precised".)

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
| **The live setting** | the live coins, the account's money, the accepted fall: on 2026-12-22, 24 coins, 538 USD, 40 % (sized for 20 %) |
| **The research years** | 2016-01-01 to the end of the last 4-month window the research read (today 32 windows, to 2026-08-31) |
| **The unused days** | a version's own: from the day after the last day read by any of its strategies' research or by its build, to yesterday (v27: from 2026-09-01) |
| **The replay without hindsight** | the version's rule played over 2018 to 2026, each 4 months by a portfolio built only from the results before them (`../orchestration/portfolio_rule_judge/`, `honest.daily.csv.gz`) |

## Before stage 1: the live setting and the coin lists
The operator sets the live setting: an input, not a test. **No number of coins is written in a rule: each test reads the lists as they are, and the version's
record keeps the lists and dates it was tested on.** No list is ever chosen by what a coin earned.
| List | On 2026-12-22 | Who is in it | It changes |
|---|---|---|---|
| **The run's coins** | 12 | drawn at random among the research coins with enough data, one per category first | at every research run |
| **The research coins** | 25 (10 more wait for their backtests) | on Kraken against USD, at least 3 years of daily prices, at least 100,000 USD traded a day (median of 12 months) | when the universe is reviewed (`coins.md`); a new coin counts once every candidate has its backtest on it |
| **The live coins** | 24 | tradeable on Kraken Futures; an unbroken history there of at least the longest need of the live version's strategies (962 days); own prices for that need plus a year (1,327 days); not excluded by the operator for its risk | on the operator's decision, or when Kraken stops a coin |

| What happens | What is done again |
|---|---|
| A list changes while no version is on the path | nothing; the next version reads the new list |
| The research coins change while a version is on the path | that version finishes on the lists of its record; the next one reads the new list |
| A live coin is **added** | for the live version and any version on the path: the history check (1), the loading (2), the missing backtests and the size, then the comparison (3) if one is under way, and the go-live checks (5). The final test (4) stays: it reads the research coins |
| A live coin is **removed** (stopped by Kraken, a hole in its prices, the operator) | at once: its position is closed; the size is measured again on the coins left; the go-live checks (5). A comparison under way is read again without it |
| The accepted fall or the money changes | the size, then 3 and 5 |

## The path
| | The business question | What is judged | The possible answers |
|---|---|---|---|
| **1. Strategy candidate** | Is this strategy worth money, and could our bot trade it? | one strategy | **CANDIDATE** / **NOT A CANDIDATE** |
| *Build (an action)* | *the standard rules make a portfolio from all the candidates* | - | *a new version, or nothing new* |
| **2. Portfolio candidate** | Is this new portfolio, as a whole, worth money, and can our bot run it? | the new version alone | **CANDIDATE** / **NOT A CANDIDATE** |
| **3. Choice** | Would it have earned more than what we trade now, for the same risk? | the new version against the live one | **BETTER** / **KEEP LIVE** |
| **4. Final test** | On days nobody used, does it still behave as its past says? | the new version alone | **CONFIRMED** / **REJECTED** / **TOO EARLY** |
| **5. Go-live** | Does our bot, on our machine, do what the backtest says? | the bot | **READY** / **REPAIR** |
| *The switch* | *Do we change now?* | - | *the operator: SWITCH / NOT NOW* |

1. **A stage judges one thing and can change only that thing.** The next stage starts only on the answer that leads to it.
2. **After stage 4 the version is closed; stage 5 repairs the bot.** One exception, said openly: a fault of a kind never seen before can
   still appear. Then its check is added to stage 1 for every strategy and a new version starts again; no test is added at the end. To
   make it rare, the bot loads the version in stage 2, before anyone compares it with the live one.

## The test data of each stage
| Stage | Dates | Do the dates move? | Coins | Do the coins move? |
|---|---|---|---|---|
| 1, real and pays | the research years, in 4-month windows; "real" must also hold from 2022 alone | **move**: one window is added when it has ended and a new run starts | the run's coins; then "real" and "does not lose" on the research coins | **move**: drawn at each run; the research list as it is |
| 1, tradable | none (a config and dates) | - | the live coins | **move** with the live setting |
| Build, and 2 | the research years; for 2, the bot also loads the version on today's candles | as 1 | the research coins; the loading on the live coins | **move**, as in the lists |
| 3 | the research years, each coin from its first usable window; the same days for both versions | as 1 | the live coins, the same for both versions | **move** with the live setting |
| 4 | the version's **unused days** | the start is fixed for a version, the end **moves every day** | the research coins of the version's record: the past it is compared with was measured there | fixed for a version |
| 5, backtest check | the last four ended windows that hourly prices cover (today 2024-09 to 2025-12) | **move** with the windows | the live coins | **move** with the live setting |
| 5, rehearsal | from the version's first unused day to the day before the run, on Kraken's own candles | the end **moves** with the day of the run | the live coins | **move** with the live setting |
**When a new window ends (the next on 2026-12-31),** new research may read it. A version built before keeps its own unused days; a version
built with research that read that window has unused days only from the day after it, so it is TOO EARLY for 60 days.

## Stage 1. Strategy candidate
Each check is yes or no. All yes: **CANDIDATE**. One no: **NOT A CANDIDATE**, the check named; asked again when its cause changes.
| Check | Metric | CANDIDATE when | NOT A CANDIDATE when | Today |
|---|---|---|---|---|
| It is real | step 5: t, the effect's average divided by its uncertainty, on at least 30 cases; the plan's supporting check | t at least 2 on the run's coins **and** on the research coins, the check passed, and the same direction from 2022 alone | one of these missing | in force (all 290 candidates' plans ask t at least 2) |
| It pays | step 6, on the run's coins, after costs: Sharpe; Sharpe minus holding's; lowest Sharpe with one window left out; trades a day | above 0; above 0; above 0; at least 0.01 | one fails | in force |
| Its gain is worth its falls | the same: yearly gain / worst fall (Calmar) | above 0.75; or 0.75 and under, when it is the only check of step 6 that fails | fails with another | in force |
| It does not lose where it trades | t of its daily return in each market type (rising, choppy or falling; calm or agitated; long or short) where it holds a position on at least 10 % of its days, research coins | above -2 in every one | -2 or under in one | in force |
| Its data exists live | each data it reads beyond its coin's prices and volume | the bot's code fetches it live today | it does not, for one | **missing** |
| Its history exists live | the days needed before its first decision (2 x `required_bars`) | at most the unbroken history on Kraken Futures of the youngest live coin, that day (SHIB: 1,300 on 2026-12-21) | more | **missing** |
**The last two checks are asked first:** they read no result and cost nothing; a strategy that fails one is not backtested.
**How a strategy can be real and paying, and still lack history live:** the research reads the coins' long price history (Kraken's spot market: BTC since 2013), the
bot warms up on the market it trades, Kraken Futures, which is younger. Example: 022-04 needs 1,880 days (its formulas read 940, the bot loads twice that);
it was confirmed (t 2.01) on 17 of the 25 research coins, 46 of its 147 windows on BTC and LTC alone; 8 coins were too young to test it.

**Sharpe:** the average daily return divided by its daily swing, times the square root of 365. **Holding:** the same coins, equal money, the same days.

## The build (an action, no test)
The standard rules only (`../orchestration/combine/card.md`): two strategies moving together (correlation 0.6 or more over at least 365 shared days) are
one bet; the largest set of different bets; the same share of risk each; the size from the accepted fall (`sizing.md`). No return is read to choose;
no strategy is added or removed by hand. The same strategies and weights as the last version: nothing new, the path stops (so were 6 of the last 10 versions).

## Stage 2. Portfolio candidate
**Why a test of its own:** good strategies can make a poor whole (they lose together, or hold each other back), and a portfolio must be good in itself
before it is compared with another: BETTER than a poor live version is not enough. The same five measures as for a strategy, by the same function
(`06_profitability/card.md`, "On a portfolio"), on every day, after costs, on the research coins; none may fail.
| Check | **CANDIDATE** (all) | **NOT A CANDIDATE** (one is enough) | v8 | v24 | v27 | Today |
|---|---|---|---|---|---|---|
| Sharpe | above 0 | 0 or under | 1.99 | 1.94 | 2.51 | in force |
| Sharpe minus holding the same coins' | above 0 | 0 or under | +0.93 | +0.88 | +1.45 | in force (step 11, "ready") |
| Lowest Sharpe with one 4-month window left out | above 0 | 0 or under | 1.85 | 1.80 | 2.40 | shown in the final test only |
| Yearly gain / worst fall (Calmar) | above 0.75 | 0.75 or under | 2.63 | 2.40 | 3.24 | shown in the final test only |
| Trades a day | at least 0.01 | fewer | met | met | met | shown in the final test only |
| The bot loads it and warms up on every live coin | all of it | one strategy refused | yes | not tried | **no** (022-04) | **missing** |
NOT A CANDIDATE: the live version stays; back to the research. A strategy refused by the bot: stage 1 lacked a check; it is added, and the build is made again.
**Its limit:** the strategies were chosen on these years, so the five measures are easily met; the bar is a floor, stages 3 and 4 are the demanding tests.
Figures: `../runs/path_to_live_test/portfolio_candidate.py` (records of 2026-12-22).

## Stage 3. Choice
**Before it answers:** 0 strategy-coin backtests missing for both versions; the size measured on the live coins too. A poor result on a coin removes
nothing. Both versions as traded live: whole units, measured costs, the same coins and days, and the same risk: each one's size is the accepted fall ÷ (2 x its
own worst fall). "Higher" is strict, on the unrounded figures.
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
| Return over them, against the 10th percentile of all stretches of the same length in the replay without hindsight, at the version's own daily swing (v27, 110 days: -0.71 %) | - | at or above it | below it |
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
| The right positions | largest gap between position and target | half a unit; more only where the order would be under Kraken's minimum (0.01 USD) | more | P2 |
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
| 2 | The build: nothing new when nothing held changed; stage 2: the five measures as a rule (today only Sharpe above holding), and the bot's loading | `update.py`, `final_test.py` (`portfolio_checks`); `trading-bot/live/` read only |
| 3 | Stage 3's missing backtests (the hourly prices of XLM, SOL, UNI, LINK, SHIB filled first), then the comparison as one tool | `../orchestration/common_record/`; `../runs/v8_against_v27/compare.py` made a tool |
| 4 | Stage 4's rule, its bar read in the replay without hindsight | `../orchestration/forward_record/` |
| 5 | One record per version with its answers | the version's folder |
| 6 | This card in place of the texts that now say something else | `combine/card.md` ("Which version trades", steps 11 and 12), `data_use.md`, `live_preparation/00_plan.md`, `06_live.md` L8 |

## Done when
The operator adopts it; the next version passes each stage once, in order, with its answers written.

# The path from a strategy to live: five tests, one question each

(Shared definition, `../HOW_WE_DESIGN_A_CARD.md`; no model call, so no prompt, model or variant sections. **Status: agreed with the operator, test
by test, 2026-12-22; not built.** Asked by the operator: "We need a standard, clear, logical process for testing from portfolio creation to go-live". How it was
settled: `../runs/PATH_TO_LIVE_TEST_RUN.md` (tried on v8, v24, v27), `PATH_TO_LIVE_REVIEW_RUN.md` (another session's review), `PATH_TO_LIVE_STEPBACK_RUN.md` (the step back).)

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
| **The research years** | 2016-01-01 to the end of the last 4-month window the research may read (today 32 windows, to 2026-08-31) |
| **The days kept aside** | the latest 12 months, which no research and no build reads: they serve the final test only. They fill up from 2026-09-01; the research's next window opens when 12 months stay kept after it (the first: 2026-09 to 2026-12, on 2028-01-01) |
| **The price series** | one series for the backtest and the live bot: the coin's spot price, then Kraken Futures' own price from its first day (2022-03 for the oldest); the bot warms up on it too |
| **The unused days** | a version's own: from the day after the last day read by any of its strategies' research or by its build, to yesterday, at most the 12 months kept aside (v27: from 2026-09-01) |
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
| 1, real and pays | the research years, in 4-month windows; "real" must also hold from 2022 alone | **move**: one window is added when 12 months stay kept aside after it | the run's coins; then "real" and "does not lose" on the research coins | **move**: drawn at each run; the research list as it is |
| 1, tradable | none (a config and dates) | - | the live coins | **move** with the live setting |
| Build, and 2 | the research years; for 2, the bot also loads the version on today's candles | as 1 | the research coins; the loading on the live coins | **move**, as in the lists |
| 3 | the research years, each coin from its first usable window; the same days for both versions | as 1 | the live coins, the same for both versions | **move** with the live setting |
| 4 | the version's **unused days** | the start is fixed for a version, the end **moves every day** | the research coins of the version's record: the past it is compared with was measured there | fixed for a version |
| 5, backtest check | the last four ended windows that hourly prices cover (today 2024-09 to 2025-12) | **move** with the windows | the live coins | **move** with the live setting |
| 5, rehearsal | from the version's first unused day to the day before the run, on Kraken's own candles | the end **moves** with the day of the run | the live coins | **move** with the live setting |
## Stage 1. Strategy candidate
Each check is yes or no. All yes: **CANDIDATE**. One no: **NOT A CANDIDATE**, the check named; asked again when its cause changes.
| Check | Metric | CANDIDATE when | NOT A CANDIDATE when | Today |
|---|---|---|---|---|
| It is real | step 5: t, the effect's average divided by its uncertainty, on at least 30 cases; the plan's supporting check | t at least 2 on the run's coins **and** on the research coins, the check passed, and the same direction from 2022 alone | one of these missing | in force (all 290 candidates' plans ask t at least 2) |
| It pays | step 6, on the run's coins, after costs: Sharpe; Sharpe minus holding's; lowest Sharpe with one window left out; trades a day | above 0; above 0; above 0; at least 0.01 | one fails | in force |
| Its gain is worth its falls | the same: yearly gain / worst fall (Calmar) | above 0.75; or 0.75 and under, when it is the only check of step 6 that fails | fails with another | in force |
| It does not lose where it trades | t of its daily return in each market type (rising, choppy or falling; calm or agitated; long or short) where it holds a position on at least 10 % of its days, research coins | above -2 in every one | -2 or under in one | in force |
| Its data exists live | each data it reads beyond its coin's prices and volume | the bot's code fetches it live today | it does not, for one | **missing** |
| Its history exists live | the days needed before its first decision (2 x `required_bars`) | at most the unbroken history of the youngest live coin in the price series, that day (Futures alone: SHIB, 1,300 days; spot then Futures: NEAR, 1,650) | more | **missing** |
**The last two checks are asked first:** they read no result and cost nothing; a strategy that fails one is not backtested.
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
It is a floor: tests 3 and 4 are the demanding ones.
Figures: `../runs/path_to_live_test/portfolio_candidate.py` (records of 2026-12-22).

## Stage 3. Choice
**Before it answers:** 0 strategy-coin backtests missing for both versions; the size measured on the live coins too. A poor result on a coin removes
nothing. Both versions as traded live: whole units, measured costs, the same coins and days, and the same risk: each one's size is the accepted fall ÷ (2 x its
own worst fall). "Higher" is strict, on the unrounded figures.
| Metric | **BETTER** (both) | **KEEP LIVE** (one is enough) |
|---|---|---|
| **The lead**, all research years: the new version's yearly return minus the live version's | larger than **what luck explains** | equal or smaller |
| The lead from 2022 | above 0 | 0 or under |
**What luck explains is computed at each comparison, never a fixed number,** in % a year, from the two versions compared: the daily difference between their returns; its
swing divided by the square root of the number of days; times 365. Two versions that behave alike need a small lead, two very different ones a large lead; more days make it smaller.
Example, v27 against v8: lead 9.1 % a year, luck 2.8 %: larger. (Returns as logarithms, so that years add up.)
It takes two equal versions for better 14 % of the time (33 % without the luck condition), and keeps a lead like v27's 89 % of the time.
Shown, deciding nothing: worst fall, Sharpe, each year.

## Stage 4. Final test
| Metric | **TOO EARLY** | **CONFIRMED** | **REJECTED** |
|---|---|---|---|
| Number of unused days | under 60 | 60 or more | 60 or more |
| Return over them, against the 10th percentile of all stretches of the same length in the replay without hindsight, at the version's own daily swing (v27, 110 days: -0.71 %) | - | at or above it | below it |
**Once, and final.** Each version takes it one time, on all the unused days it has that day (v28: about 4 months; 12 months once they are kept). CONFIRMED closes the version;
REJECTED ends it, and it is not adjusted and tried again. A version built again for another reason than its result on these days is a new version and takes its own test.
Shown, deciding nothing: holding the coins, the live version.
| Length | Catches a version that stopped working | Rejects a sound one |
|---|---|---|
| 110 days | 36 to 39 % | 10 % |
| 12 months | 50 to 72 % | 10 % |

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

## What is to build
| # | What | Where |
|---|---|---|
| 0 | **First, before any research run:** the research's windows stop at 2026-08-31 until 12 months are kept aside | `data_use.md` ("Refreshed"), the windows file |
| 0b | The one price series, spot then Futures, in the backtest and the bot; the traded volume of the two markets made comparable (6 of v27's 37 strategies read it) | `trading-bot/` (shared code: proof and the operator's go), topic 9 |
| 1 | Stage 1's two missing checks, for every candidate | `../orchestration/combine/helper/update.py` (`candidates`) |
| 2 | The build: nothing new when nothing held changed; stage 2: the five measures as a rule (today only Sharpe above holding), and the bot's loading | `update.py`, `final_test.py` (`portfolio_checks`); `trading-bot/live/` read only |
| 3 | Stage 3's missing backtests (the hourly prices of XLM, SOL, UNI, LINK, SHIB filled first), then the comparison as one tool | `../orchestration/common_record/`; `../runs/v8_against_v27/compare.py` made a tool |
| 4 | Stage 4's rule, its bar read in the replay without hindsight | `../orchestration/forward_record/` |
| 5 | One record per version with its answers | the version's folder |
| 6 | This card in place of the texts that now say something else | `combine/card.md` ("Which version trades", steps 11 and 12), `data_use.md`, `live_preparation/00_plan.md`, `06_live.md` L8 |

## Done when
The next version (v28) passes each test once, in order, with its answers written.

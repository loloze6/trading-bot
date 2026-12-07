# Topic 66: sizing, how much money each coin's position carries

Status: open (the analysis done; decisions pending: the weight rule, the account, the minimum order)  
Where: the portfolio's money, from the research's strategies to the live bot's orders (`orchestration/combine/card.md`
rules 5 and 6; `live_preparation/03_size.md`, `02_target_per_coin.md`); next steps F5, F8  
Opened: 2026-12-06, by the operator ("Coming back to sizing"), discussed with the designer until 2026-12-07. Measures:
`../runs/f5_sizing/` (each script says what it measures; its `.json` holds the numbers).

## Question
**How much money should each coin's position carry, so that the portfolio takes the risk the operator chose, each
factor of the sizing has one stated job, and the bot can place the orders on Kraken?**

## The words
The multipliers' definitions and when each is computed again live in `../common/sizing.md` (the shared definition); the table below is the discussion's vocabulary.

| Word | Meaning |
|---|---|
| **Raw signal** | what a strategy measures on a coin's bars (e.g. the distance of the RSI from its extreme) |
| **Forecast** | the raw signal standardised: 10 × raw ÷ the average absolute raw value over the strategy's last N values (N = 60 bars for most), capped at ±20 (`registry.standardise`, target 10). So its average absolute value is 10 on the days the strategy speaks |
| **Volatility target** | a position at forecast 10 aims at 2 % a day, 38.2 % a year (2 % × √365; the operator, 2026-11-13, `03_test_plan/card.md`) |
| **Allocation** | the strategy's position as a share of its money: forecast ÷ 10 × 38.2 % ÷ the coin's yearly volatility over the last 60 days, capped at 2 (`strategies.sizing`) |
| **Weight** | a strategy's fixed share of each coin's money (rule 5: 1 ÷ the number of strategies in its most crowded box) |
| **A coin's money** | account ÷ the number of coins |
| **Size** | one number that multiplies every position (`03_size.md`) |
| **Active day** (of a coin) | a day at least one strategy holds a position on the coin (at the previous close) |
| **Weight in use** | on an active day, the sum of the weights of the strategies holding a position on the coin |
| **Coin factor** | multiplies a coin's combined position so that the coin moves a set daily volatility |
| **Correlation factor** | multiplies every coin so that the portfolio, whose coins do not move together, reaches the same daily volatility (the standard "diversification multiplier") |
| **Kraken unit** | the smallest quantity Kraken accepts for a coin's perpetual (e.g. 0.0001 BTC ≈ 4.57 USD, 1 ADA ≈ 0.13 USD) |

## The chain, as built (one coin)
1. Each strategy: raw signal → forecast (average absolute 10 when it speaks) → allocation (2 % a day at forecast 10).
2. A strategy's money on the coin = size × weight × account ÷ number of coins; its position = allocation × that money.
3. The coin's target = the sum of its strategies' positions (one per coin: opposite bets cancel before an order).
4. One order per coin per hour = target − position, rounded to the Kraken unit.

## The operator's design (2026-12-07)
One combined forecast per coin with an average absolute value of 10, so each coin moves 2 % a day; then one factor, the
correlation factor, and nothing else: "the only goal of the factor sizing is to compensate this correlation".

## What was measured (v8, its 15 strategies on the 25 portfolio coins, common records, 2016 to 2026)
**The mechanics are right.**
- At every entry, the position is the allocation formula exactly: ratio 1.00 on the 6 strategies checked
  (`sizing_at_entry.py`).
- While a position is held, the coin's volatility is 1.0 to 1.34 times the estimate it was sized on (the 60-day
  estimate lags).
- An earlier "1.6 to 5.8 times too much risk" was a measuring error: it compared positions with the forecast at entry,
  while positions follow the forecast after entry (001-01: 5.9 at entry, 10.7 while held) or are kept for their holding
  period (018-05: 72 hours).

**The forecast's scale.**

| Measure | Value |
|---|---|
| Average absolute forecast of a strategy, on the days it speaks | about 10 (median 9.8; 4.4 to 15), as designed |
| Share of days a strategy speaks | median about 6 % (0.1 % to 47 %) |
| The combined forecast per coin (Σ weight × forecast), average absolute value | **1.5**, not 10 |

**Why a coin moves less than its target** (`why_coins_move_less.py`):

| Cause | Measured | Weight in the explanation |
|---|---|---|
| Few strategies hold at once | median 2 of 15 (mean 2.6); weight in use 0.27 | **main** |
| Weights per box sum below 1 | 0.20 to 1.00 by box, about 0.6 on average | small (fixing it: the coin's volatility 0.80 → 0.91 % a day) |
| Strategies on a coin cancel each other | net ÷ gross position 0.84 | minor (16 %) |
| A held position is below its allocation at forecast 10 | 0.55 of it | the forecast's own spread |
| A coin is active | 95 % of days (15 strategies, each holding for a while) | so "flat days" are not the cause, "few at once" is |

**The levels.**
- Each coin moves 0.80 % a day (0.67 to 1.31 %) and the portfolio 0.52 % a day (10 % a year).
- The correlation factor is 1.61, the same on all days and on active days only.
- Money in use: 8 % of the account on average, 62 % at most (measured day by day; an earlier "2 %" mixed hourly and
  daily rows).

**The trap of "average 10" for strategies that speak rarely.**
- Volatility follows the few strong days, not the average.
- Scaling the combined forecast to an average of 10 (×6.6) would make coins move about 5 % a day, not 2 %.
- So the coin is scaled on its measured daily volatility, not on the average forecast.

## The setups tried, all at the same risk (20 % a year)

| # | Setup | Sharpe | Yearly | Worst fall | Note |
|---|---|---|---|---|---|
| 0 | Rule 5 fixed weights, one size (2.0) | **2.068** | +41.4 % | 15.6 % | today |
| 1 | The operator's design: a coin factor (all days) × correlation factor 1.61 | 2.072 | +41.4 % | 15.9 % | same result; each factor one job |
| 1b | The same, the coin factor on active days only (0.77 to 1.53, median 1.28) | 2.073 | — | 15.3 % | the cleaner definition: never compensates flat days |
| 2 | Weights per box: the strategies placed in a box share all of it (1 ÷ n of the box) | 2.113 | +42.3 % | 15.6 % | small gain; measured 2026-12-03 as "box of the day" (+77 % against +80 % at a 20 % fall), rejected |
| 3 | A risk factor per strategy (its volatility over all days), 2026-12-02 | — | +42 % at a 20 % fall against +80 % | — | parked: it gives the money to the rare traders |
| 4a | The coin's money shared equally among the strategies holding (1 ÷ number holding) | 1.911 | +38.2 % | 16.8 % | positions when held +48 %; tiny positions 2.6 % against 4.5 % of held days |
| 4b | The same in proportion to the rule 5 weights | 1.927 | +38.5 % | 16.4 % | as 4a |
| 5 | A coin factor per box (12 numbers, capped) | not measured | | | dropped for 4 (dynamic, no estimate, no lookahead) |

In 4a and 4b, a single strategy carries the coin alone on 25 % of the held coin-days.

## Findings
1. The sizing does what it says; the idle money is not a defect of the formula.
2. It comes from few strategies speaking at once. Each way tried to put it to work by stretching the signals present
   (3, 4a, 4b) loses at equal risk: a lone signal given more money is diluted. Fixing the weights (2) gains little.
3. At equal risk only the total multiplier matters for the backtest's result; the operator's two factors (1b) give it
   with each factor named.
4. The backtest's result assumes positions of any size. On Kraken a coin's position is a whole number of units: at 500
   USD a BTC position wanted at 3.45 USD is 0 or 4.57 USD. **No result above includes that.** (The next question, below.)

## The next question: the minimum order (the operator, 2026-12-07)
When a coin's target is below one Kraken unit, the bot holds 0 or 1 unit: the position goes on and off instead of
following the forecast. That costs Sharpe live, and more as the account is smaller. So the setups must be compared
**after rounding to Kraken's units, at the real account**: setup 4a's bigger, more even positions may lose less to
rounding than setup 0 loses, and its 0.15 lower Sharpe before rounding could be paid back.

To measure: setups 0, 1b and 4a, each coin-day's position rounded to whole units at each day's price (the unit's value
changes with the price), at 500, 1,000 and 2,000 USD: the Sharpe, yearly return and worst fall after rounding, and the
share of coin-days where the wanted position is under one unit.

## Options
| Option | Gain | Risk |
|---|---|---|
| A. Keep rule 5's fixed weights; size by the operator's two factors (1b) | the tested result; each factor named | small positions at a small account |
| B. Share the coin's money among the strategies holding (4a) | bigger, more even positions | −0.15 Sharpe before rounding; one strategy alone on 25 % of days |
| C. Decide between A and B after the rounding measure | the choice on the result the bot will really get | one more measure |

Recommended: **C**. The difference between A and B is a trade between a better backtest and fewer orders lost to
rounding, so it is decided on the numbers after rounding, not before.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| 2026-12-07 | The operator's two factors, with a switch back to one size (`portfolio.json`, `coin_scaling`; built on branch `coin-scaling`, its proof pending) | the operator ("Go. Let's make it parametrized so that we can switch it on/off") | each factor one job; the same result as one size | scaling the combined forecast to an average of 10 (5 % a day on rare signals) |
| 2026-12-07 | The coin factor measured on active days only | the operator | never compensates flat days | all days (the same result, a looser definition) |

## Status and next
Waiting:
- the rounding measure (C);
- then the operator's choice between A and B, and the account (500 USD as a live test, or about 2,000 USD to trade v8
  as tested);
- the `coin-scaling` branch's proof, then the operator's go to merge it into master.

# Topic 66: sizing, how much money each coin's position carries

Status: **closed 2026-12-07** (the operator: "We close sizing topic?"): the multipliers defined (`../common/sizing.md`), built and merged (the coin factors' switch, master `01a4dcfe720`), computed per version (`combine/helper/sizing.py`); the live tool's part pending (branch `live-sizing-factors`); the account and the coins: topic F4  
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
   USD a BTC position wanted at 3.45 USD is 0 or 4.57 USD. The setups above assume positions of any size; the next
   section measures them after rounding: the portfolio's result holds, the drift is per coin.

## The minimum order, measured (the operator, 2026-12-07)
When a coin's target is below one Kraken unit, the bot holds 0 or 1 unit: the position goes on and off instead of
following the forecast. So the setups were compared **after rounding to Kraken's units** (`../runs/f5_sizing/rounding.py`):
each coin-day's position rounded to whole units at the previous close's price, 25 coins, 20 % a year.

| Setup | No rounding | 100 USD | 250 USD | 500 USD | 1,000 USD | 2,000 USD | 5,000 USD |
|---|---|---|---|---|---|---|---|
| 0. Rule 5 weights, one size | 2.07 | 2.14 | 2.09 | 2.09 | 2.09 | 2.08 | 2.08 |
| 1b. The operator's factors | 2.07 | 2.13 | 2.09 | 2.11 | 2.08 | 2.09 | 2.08 |
| 4a. Shared among holders | 1.91 | 2.03 | 1.93 | 1.93 | 1.91 | 1.92 | 1.91 |
| Held coin-days rounded to 0 (setup 0) | — | 37 % | 19 % | 10 % | 5 % | 2 % | 1 % |

- **The portfolio's result does not drop with rounding**, even at 100 USD: each coin's rounding is unbiased noise and
  averages out over 25 coins. Setup 4a gains nothing from rounding and stays about 0.15 below.
- **Per coin, the drift from the backtest is predicted by one number: the Kraken units in a normal position**
  (`../runs/f5_sizing/rounding_by_coin.py`; correlation −0.89; the coin's volatility −0.24, the number of strategies
  holding −0.04). A **normal position** is what the bot typically holds on a coin on a day it holds something: account ÷
  number of coins × about 17 % (22 % with the max drawdown factor).

| Units in a normal position | The coin's result against the backtest |
|---|---|
| 10 or more | under 5 % off |
| 3 to 6 | 5 to 12 % off |
| about 1 | about 20 % off |
| under 1 | 45 to 70 % off |

- Not in this measure: the fees of positions going on and off, the bot's rebalancing band, futures against spot
  prices: stage 5 (next steps F7, run C).
- Dropping the small positions did not hurt (at 100 USD: Sharpe 2.07 → 2.14, worst fall 15.6 → 14.7 %), within noise:
  whether weak forecasts pay is topic 67 (parked).

## The fourth multiplier: the max drawdown factor (the operator, 2026-12-07)
"I would change lever 4 to max drawdown factor. Indeed, that's the goal": the portfolio's risk is set from the worst
fall the operator accepts. Max drawdown factor = the accepted fall ÷ (2 × the portfolio's worst fall over its history
at the coin and correlation factors, on the coins traded); 2 is the planning margin (the final test: 1.7 times the
research's worst fall). v8, 25 coins, 40 % accepted: 40 ÷ (2 × 15.3) = **1.30**. Written in the bot's file as `size`.

## Outcome
| Point | Outcome |
|---|---|
| The chain and its multipliers | defined in `../common/sizing.md`: position volatility factor, coin factor, correlation factor, max drawdown factor; when each is computed again |
| The weights | rule 5's fixed weights kept: weights per box, a risk factor per strategy and the money shared among the holders all lose or gain nothing at equal risk, before and after rounding |
| The coin and correlation factors | built with a switch back to one size (`live_preparation/03_coin_scaling.md`; master `01a4dcfe720`); computed per version by `orchestration/combine/helper/sizing.py` (`sizing.json`; v8 written) |
| The max drawdown factor | defined; computed by the same helper; the live tool writes it as `size` (branch `live-sizing-factors`, the operator's go; its merge into master: the operator's go) |
| The minimum order | measured: no loss for the portfolio; per coin, the units in a normal position predict the drift; a rule "at least 3 units" proposed for the coin choice (topic F4) |
| Money in use | with the factors, positions about 2.9 times the research's on the 20 live coins: about 200 % of the account at peaks (an estimate); leverage is accepted (the operator, 2026-12-07: "i am fine into using leverage. We just need to structure it"): its structure is next steps F10 |

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| 2026-12-07 | The operator's two factors, with a switch back to one size (`portfolio.json`, `coin_scaling`); merged into master `01a4dcfe720` | the operator ("Go. Let's make it parametrized so that we can switch it on/off"; "Go for merge") | each factor one job; the same result as one size | scaling the combined forecast to an average of 10 (5 % a day on rare signals) |
| 2026-12-07 | The coin factor measured on active days only | the operator | never compensates flat days | all days (the same result, a looser definition) |
| 2026-12-07 | The fourth multiplier is the max drawdown factor, computed from the accepted fall | the operator | the goal is the worst fall accepted, not a hand-picked size | a size by hand |
| 2026-12-07 | The factors computed per version and by the live tool (changes 1 and 2) | the operator ("1 and 2") | no manual step; computed again by the rules of `common/sizing.md` | |
| 2026-12-07 | Rule 5's fixed weights kept | the operator ("Ok for decision keep rule 5's fixed weights"), on the designer's recommendation after the rounding measure | no setup tried gains at equal risk, before or after rounding | weights per box, risk factor per strategy, money shared among the holders |

## Status and next
Closed. Left elsewhere:
- the live tool's part, then its merge (branch `live-sizing-factors`);
- the account and the coins (F4, with the units rule);
- money in use above the account at peaks (F10);
- stage 5's runs (F7);
- whether weak forecasts pay (topic 67);
- the two strategies scaled differently (F9).

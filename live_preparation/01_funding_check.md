# Stage 1: what perpetual futures' funding would cost portfolio v8

Status: done (2026-12-02); the operator's reading to come. A picture, no backtest rerun. The scripts: `funding/`; the fetched data:
`funding/data/`; the run's outputs: `funding/out/`.

## Business objective, one question
**If v8 traded perpetual futures instead of spot, how much would funding take from its return, year by year?**

The operator: "funding normally are very small and not changing critically the result; do a quick assessment check to
double confirm".

## Definition (plain words first)
- **A perpetual future** is a futures contract with no end date. To keep its price close to the coin's spot price,
  the holders of the two sides pay each other at regular times: this payment is **funding**.
- **The funding rate** is the size of one payment, as a share of the position's value. When it is positive, the longs
  (betting on a rise) pay the shorts; when it is negative, the shorts pay the longs. Binance pays every 8 hours; Kraken
  Futures (the venue the bot targets) pays every hour, at a rate quoted per hour.
- **What v8 pays on a coin and a day** = v8's net position on that coin that day × the sum of that day's funding rates
  on that coin. A long pays a positive rate; a short receives it.
- **v8's net position on a coin and a day** is built as the portfolio builds its return (`combine.py`, rule 6): each
  strategy's position on that coin (+1 full long, −1 full short, 0 out) times its weight in v8, summed over the 15
  strategies; then, as the portfolio's daily return is the mean over the coins it trades that day, its daily funding
  is the mean over the same coins of their funding. The position paying a day's funding is the one held after the
  previous day's close (the one that earns that day's return).
- **v8's yearly funding cost**, in points, is the sum of its daily funding over a year (a cost of 1 point takes v8 from
  +21.6 % to about +20.6 % a year).

## Expected outcomes, written before computing
| Outcome | What it would look like | What it would mean |
|---|---|---|
| A. Negligible | under 1 point a year, every year | spot is a fair stand-in; stage 1 closed |
| B. Small but visible | 1 to 3 points a year, mostly in the bull years (2021, 2024) when funding is high | v8 holds; noted for the bot's parameters (stage 3) |
| C. Material | several points a year, mostly from long exposure in rising years | v8's long side to be judged again after funding before going live |
| D. A gain | a net receipt (v8's shorts receiving more than its longs pay) | spot understates v8 slightly |

The designer's guess: A. v8 is out of the market most days and long on many of the days it is in, so it pays; but its
net position, averaged over its coins, is small (its weights are 0.1 to 0.33 and most strategies hold a few days at a
time), so a typical rate of 0.01 % per 8 hours (about 11 % a year on a full position held all year) should shrink to a
fraction of a point.

## Data and its gaps
| Source | What | Coins | Period | Share of v8's coin-days | Share of v8's exposure |
|---|---|---|---|---|---|
| Kraken Futures (the venue), public API | hourly rate, `PF_<coin>USD` | all 25 | the last 12 months only (the API gives no more): v8's days from 2025-11-27 | 12.2 % | 11.7 % |
| Binance USD-M perpetuals, public archive `data.binance.vision` | rate every 8 h | all 25, each from its listing (BTC, ETH, BCH 2020-01; most alts 2020; INJ, LDO 2022; PEPE, SUI 2023; ONDO, TAO 2024) | to 2026-11 | 72.1 % | 75.0 % |
| **Assumed**: the median, that day, of the coins that have a rate | | coins not yet listed in 2020 to 2024 | | 0.8 % | 0.6 % |
| **Assumed**: the median daily rate over every coin-day with a rate: **0.0237 % a day** (about 0.008 % per 8 h) | | all | **2016 to 2019: no perpetual of these coins on these venues** | 14.9 % | 12.7 % |

- Binance stands in for Kraken before 2025-11. On the 6,821 coin-days both have (2025-11-27 to 2026-08-31): Kraken's
  mean −0.0128 % a day, Binance's −0.0015 %, correlation 0.59. Same size and direction (so Kraken's hourly rate summed
  over 24 hours is in the same units as Binance's three 8-hour rates); Kraken was the cheaper of the two for a long.
- Why the other sources were not used: Binance's and Bybit's APIs refuse this machine's location (451, 403); BitMEX
  (history from 2016, BTC and a few alts) refused too (403). The operator's bulk Kraken export
  (`trading-bot/local_data/README.md` §2.2, 480 files) is on the operator's machine only.
- The local `trading-bot/local_data/*funding_8h.csv` (AVAX, SOL) were not used: AVAX is in Binance's archive, SOL is a
  final coin.
- Why this cannot leak: the check prices a finished portfolio with funding read after the fact; no strategy's decision
  reads funding or anything this check writes.

## Result
v8's books, weights, coin-days and returns are the stored ones: without funding the script gives back
`measures.json` exactly (Sharpe 2.161, yearly 21.6 %, 3,864 days).

**Why it is small, in one line**: v8's net position on a coin it trades is on average **0.105 of a full position**
(its weights are 0.1 to 0.33 and its strategies are out most days); 0.105 × the ~11 % a year a full long would pay at
0.01 % per 8 h ≈ 1.2 points.

| | Without funding | With funding | Change |
|---|---|---|---|
| Funding cost, points a year | | **1.20** (12.7 over the whole 10.6 years) | |
| Sharpe | 2.161 | **2.037** | −0.12 |
| Yearly | 21.6 % | **20.2 %** | −1.4 pts |
| Worst fall | 6.57 % | 6.59 % | +0.02 pts |
| Yearly at a 20 % worst fall (scale) | 80.1 % (×3.15) | 73.2 % (×3.15) | −6.9 pts |

**By year** (points of v8's return):
| Year | Source | Mean daily rate | v8's return | Funding cost | of which net-long coin-days | of which net-short |
|---|---|---|---|---|---|---|
| 2016 | assumed | 0.024 % | 23.2 | 0.99 | 1.14 | −0.15 |
| 2017 | assumed | 0.024 % | 59.3 | 0.76 | 0.80 | −0.04 |
| 2018 | assumed | 0.024 % | 10.3 | 0.11 | 0.29 | −0.18 |
| 2019 | assumed | 0.024 % | 16.0 | 0.52 | 0.68 | −0.16 |
| 2020 | Binance (95 %) | 0.060 % | 44.6 | **3.94** | 4.03 | −0.09 |
| 2021 | Binance | 0.092 % | 34.5 | **3.30** | 3.44 | −0.14 |
| 2022 | Binance | −0.005 % | 3.5 | 0.05 | −0.02 | 0.06 |
| 2023 | Binance | 0.015 % | 21.3 | 1.06 | 1.06 | 0.00 |
| 2024 | Binance | 0.033 % | 27.5 | 1.52 | 1.64 | −0.12 |
| 2025 | Binance (91 %), Kraken | 0.004 % | 0.0 | 0.29 | 0.30 | 0.00 |
| 2026 (to 08-31) | Kraken | −0.014 % | 1.5 | 0.16 | 0.00 | 0.16 |

The worst year: 2020, 3.9 points of a 44.6-point year. In the flat years (2022, 2025, 2026) funding is near zero or
negative, so it costs little exactly when v8 earns little.

**By side**: v8 is net long on 76 % of its days and net short on 24 % (coin-days: 60 % long, 33 % short, 7 % flat).
The net-long coin-days cost +1.26 points a year; the net-short ones bring −0.06 (a small receipt).

**By coin** (points a year): BTC 0.21, ETH 0.15, LTC 0.15, XRP 0.11, XMR 0.10, ZEC 0.09, ADA 0.07; the 18 others
0.05 or less each (TAO, ONDO, INJ, LDO, PEPE ≤ 0.005).

**Checks of the definition and the assumption**
| Variant | Cost, points a year | Sharpe | Yearly |
|---|---|---|---|
| Main (position held hour by hour, averaged over the day) | 1.20 | 2.037 | 20.2 % |
| Position at the previous day's close | 1.20 | 2.038 | 20.2 % |
| Gaps at a flat 0.01 % per 8 h | 1.25 | 2.032 | 20.1 % |
| Pessimistic: 2016 to 2019 at 2021's mean rate (0.092 % a day, the highest year), computed from the table (the cost on an assumed day is proportional to the rate) | about 1.85 | (not run) | about 19.6 % |

## What it means for the go / no-go
**Outcome B, small but visible** (the designer's guess, A, was wrong by a little): about 1.2 points a year
(1.9 in the pessimistic case for the years with no data), up to 4 points in the bull years 2020 and 2021, all from
v8's long side. v8 holds: Sharpe 2.04 instead of 2.16, yearly 20.2 % instead of 21.6 %, the worst fall unchanged, still
far above holding the coins (Sharpe 1.06). The operator's "funding does not change the result critically" holds; it is
not negligible, it costs 0.12 of Sharpe.
For stage 3 (the bot's parameters): at a 20 % worst fall (×3.15) funding grows with the scale: 6.9 points a year.
For the final test: the final coins' report will be spot-based like v8's; subtract about 1 to 1.5 points a year.

## Untested
- Kraken's own history before 2025-11 (Binance stands in; on the shared 9 months Kraken was cheaper for a long). The
  operator's bulk Kraken export would replace the stand-in, if wanted.
- 2016 to 2019 (13 % of v8's exposure): no perpetual data; an assumption, bounded above by the pessimistic line.
- Futures prices instead of spot (basis), futures' trading fees and margin: not reopened (plan, stage 1).
- Funding was not fed into the engine: the strategies' decisions are unchanged; a strategy that would avoid paying
  funding is not considered.

## Decisions
| Date | Decision | By | Why |
|---|---|---|---|
| (none yet) | the operator's reading of this check | | |

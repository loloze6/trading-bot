# Study: how much can the bot really earn by the end of 2027? (started 2026-12-23)

Branch `study-1m-20261223`. Scripts and outputs: `runs/study_1m/`. No live file, no order, nothing merged. Days after 2026-08-31 choose and tune nothing.

## State (2026-12-23 19:00 Paris)
| Lead | State |
|---|---|
| The arithmetic | done, below |
| 1. Capacity | done on 11 samples of the books (finding 13); sampling goes on |
| 2. One coin against another | failed on 35 coins, and by a little on the 50 most traded of every pair Binance ever listed (finding 9); 2022 on left unread |
| 3. Outside information | nothing found in 14 variants |
| 4. What limits the return | maker orders, skipping small trades, sizing by swing, more coins: no gain; netting: our costs are over-counted |
| Daily strategies on another hour of the day | queued (`noon.py`) |
| 5. When to add money | first reading (finding 17); the conditions to write |
| The honest figure on the prices the bot trades | done: +44 to +57 % a year from 2022, about +14 % from 2025 (finding 11) |

## The arithmetic
Goal: 1,000,000 USD won between now and 2027-12-31.
| Start | Money multiplied by |
|---|---|
| 538 USD | 1,860 |
| 10,000 USD | 101 |

**What we measure.** Test 3's +63.6 % a year (v28, 20 % worst fall) is read on years its strategies were found on. The replay without hindsight (`combine/portfolios/v28/honest.daily.csv.gz`: each 4 months traded by a portfolio built on the results before them; research coins), at one size giving a 20 % worst fall:
| Days | A year | Sharpe (± its error) |
|---|---|---|
| 2018-09 to 2026-08 | +67.6 % | 2.12 ± 0.35 |
| 2018-09 to 2021 | +127 % | 2.88 ± 0.55 |
| 2022 to 2026-08 | +35 % | 1.44 ± 0.46 |
| 2025 to 2026-08 | +9 % | 0.51 ± 0.78 |

It is not free of hindsight: its rules and its pool of ideas were written by people and models who had seen these years. It charges the engine's costs (about 16 bps; paid: 9.5) and no funding.

**What the goal asks.** The fastest a bet can grow is fixed by its Sharpe S: at best e^(S²/2) a year, with a yearly swing of S x 100 %.
| | Sharpe needed, at the size that grows fastest | What that size does |
|---|---|---|
| x 1,860 | 3.9, every day of the year | a swing of 390 % a year: falls of 90 % and more are normal |
| x 101 | 3.0 | a swing of 300 % a year: the same |

On the replay's own days from 2022, the size that grows fastest gave x 2.9 a year, with an 80 % worst fall; over all days x 11, with a 93 % fall. **No size reaches x 101.**
**Capital that would win 1,000,000 USD in a year,** if the market could take it (lead 1): 1.6 M at +64 %, 2.9 M at +35 %, 11 M at +9 %.

## Findings
All on the replay without hindsight unless said; 25 research coins, **spot prices** (test 3 found v28 falls deeper on the traded prices: these returns are too high until `joined_replay.py` ends), each line sized to a 20 % worst fall.

**1. The replay's pool hides little hindsight** (`pool_hindsight.py`). Its pool was confirmed on all years. The same simple rule played on every idea ever tried (2,006, failures included) gives Sharpe 1.29, on the kept pool 1.27 (error 0.39); per idea taken, 84 % of the kept pool's result. Above the 80 % written before: the replay stands. Not measured: the ideas were written in 2026 by a model that knows these years.

**2. Costs decide a large part of the return** (`capacity.py`, 1 book sample):
| Cost of a trade | A year | From 2022 | From 2025 |
|---|---|---|---|
| the engine's (about 16 bps) | +67.6 % | +35.1 % | +8.8 % |
| paid by the live bot (9.5 bps), and funding | +96.0 % | +56.0 % | +20.7 % |

**3. The bot sends 82 % of the trades we charge** (`netting.py`): it sends one order a coin where our calculations, test 3 included, charge each strategy's own (v28 81.7 %, v8 82.8 %: the choice between them does not move).

**4. Capacity** (`capacity.py`; from 2022, a year):
| Account | One order at a time | In 6 parts, the book refilling between them (assumed) |
|---|---|---|
| 1,000 | +62 % | +62 % |
| 10,000 | +61 % | +62 % |
| 100,000 | +54 % | +61 % |
| 300,000 | +40 % | +58 % |
| 1,000,000 | +22 % | +48 % |
| 3,000,000 | +8 % | +32 % |
| 10,000,000 | -3 % | +15 % |

The account's size is not the limit up to about 100,000 USD.

**5. Maker orders (F12) cost more, not less** (`maker.py`, `maker_minutes.py`; Kraken Futures' own candles): paying at once 8.4 bps; resting 2, 5, 15 minutes then paying: 11.2, 12.6, 14.4; resting 1, 2, 4 hours: 16.8, 18.9, 19.7. After a decision the price goes on in the trade's direction (6 bps in the first hour, 25 in a day), so the orders not filled cost more than the fee saved. Speed is worth money; a resting order is not.

**6. No gain:** leaving small trades out (`buffer.py`, Sharpe from 2022 1.62 to 1.64 against 1.64); sizing by the recent swing (`sizing_coins.py`, 1.64 and 1.73 against 1.78); more coins (12 coins 1.68, 18 coins 1.77, 25 coins 1.78).

**7. One coin against another, 35 coins** (`cross_section.py`, days to 2021): the best of 9 variants has t 0.94; asked 2.5. Not read from 2022. The test was weak: with 6 to 22 coins a true Sharpe of 1 gives t 2.2.

**8. Outside information** (`outside.py`): 14 variants on days to 2021; 1 passed (the US 2-year rate on the portfolio, t -3.3) and changed sign from 2022 (+0.5).

**9. One coin against another, the 50 most traded pairs of the day, dead coins included** (`cross_section_wide.py`, days to 2021, 15 bps a trade): **fails the bar written before (t 2.5), by a little.**
| Long the coins that rose most over | Sharpe | t |
|---|---|---|
| 7 days | 0.64 | 1.25 |
| 14 days | 1.07 | 2.09 |
| 28 days | 1.16 | 2.26 |
| 56 days | 0.70 | 1.37 |
| 112 days | 0.17 | 0.33 |

The four others (last days' fall bought back, 1 and 3 days; calm coins; rising volume): Sharpe -3.56 to 0.19. 28 days earned in each year 2018 to 2021 (+18 to +50 points), as did 14 days. It is the best of 18 tries, so luck is not excluded. The bar is not lowered after the result, and **2022 to 2026 was not read**: those years stay clean for one test of this idea, if the operator wants it. Funding is not charged; whether Kraken Futures lists these coins was not checked.

It would help if it is real (`momentum_adds.py`, days to 2021): correlation with the portfolio 0.00; a quarter of the risk in it takes the Sharpe from 2.64 to 2.93 (asked before: +0.2). Read there on its best years: the real gain is smaller.

**10. The bot is already fast enough.** The price goes on 6 bps in the hour after a decision, but the live bot's orders leave 16 to 28 seconds after the hour (`live_preparation/02_clock.md`, `06_live.md`): nothing to win there.

**11. The honest figure, on the prices the bot trades** (`joined_replay.py`: 76 strategies, 0 failed; `traded.py`, `traded_costs.py`). Replay without hindsight, 2022 to 2026-08, 25 research coins, funding, 9.5 bps a trade, one size giving a 20 % worst fall:
| | A year | Sharpe (± 0.46) | 2022 | 2023 | 2024 | 2025 | 2026 to Aug |
|---|---|---|---|---|---|---|---|
| Every strategy's trade paid | +44 % | 1.65 | +45 | +53 | +119 | +18 | -5 |
| Only the trades the bot sends (82 %, finding 3) | +57 % | 1.82 | +56 | +68 | +149 | +26 | 0 |
| The same, on spot | +64 % | 1.93 | +68 | +71 | +137 | +27 | +25 |

Expected before: 33 to 38 %. It is better, and three things hold it down: **from 2025 it gives about +14 % a year** (Sharpe 0.5 to 0.7 ± 0.78); the size is chosen knowing the worst fall; the ideas were written by a model that knows these years.

**12. The cost of a trade is what the result hangs on** (traded prices, trades sent):
| Cost | 4 bps | 6 | 8 | **9.5 (paid)** | 12 | 16 (the engine) |
|---|---|---|---|---|---|---|
| A year | +78 % | +70 % | +62 % | **+57 %** | +42 % | +22 % |

**13. Capacity on the traded prices** (11 book samples, small orders raised to the 9.5 bps paid; a year, from 2022):
| Account | One order | In 6 parts (the book refilling: assumed) |
|---|---|---|
| 1,000 to 10,000 | +57 % | +57 % |
| 100,000 | +49 % | +56 % |
| 300,000 | +36 % | +54 % |
| 1,000,000 | +21 % | +44 % |
| 3,000,000 | +9 % | +30 % |

**14. The hourly strategies were chosen without 9 of the coins they trade.** Their records hold no day of ALGO, ATOM, BCH, CRV, DOT, FIL, GRT, LDO, PEPE and part of XRP (from 2022: about 40 % of their coin-days): Kraken spot's hours for them were completed on 2026-12-22 and 23, after the records were made. v8 (3 hourly strategies) and v28 (8) trade most of these coins. It is no loss at the paid cost: those coins gave them Sharpe 0.84, the recorded ones 0.97. Trading only the recorded coins (`record_coins.py`) gives 1.75 against 1.82: not proposed. To do by the operator's go: remake these records, so the next version is chosen on them.

**15. Hourly strategies pay on the traded prices at the paid cost** (alone: Sharpe 0.96, spot 0.93), not at the engine's. In 2026 they lost (-18 %).

**16. The research's cost turns few ideas away** (`paid_choice.py count`): at the paid cost, 9 of the 165 confirmed ideas turned away as not paying would enter; 84 ideas have no chart file and were not read.

**17. When to add money, first reading** (`adding_money.py`, 20,000 years drawn from finding 11's days, trades sent):
| If the edge is | 1 year in 10 below | The middle year | 1 in 10 above | Years lost | A fall over 20 % |
|---|---|---|---|---|---|
| as measured | +10 % | +54 % | +130 % | 4 % | 16 % |
| half of it | -14 % | +21 % | +81 % | 24 % | 50 % |
| none | -32 % | -5 % | +42 % | 57 % | 81 % |

Three months of results tell almost nothing: a bot with no edge passes the test 41 times in 100 (a true edge 79). After 6 months 27, after 12 months 10.

## Running
- `noon.py`: do the 60 daily strategies also earn on days closing at 12:00 UTC? Rules and expected outcomes are in the file.
- `paid_choice.py replay`, after it: the replay choosing at the paid cost.

## Child sessions
None.

## Variants tried (every one is counted)
| Lead | Variants | Looked at from 2022 |
|---|---|---|
| 2, 35 coins | 9 | 0 |
| 2, 28-day momentum beside the portfolio | 1 | 0 |
| 2, every Binance pair | 9 | 0 (none passed) |
| 3, outside information | 14 | 1 |
| Only the coins with a record | 1 (thought of after a result) | 1 |
| Choosing at the paid cost | 1 | 1 (running) |
| Daily strategies at noon | 1 | 1 (running) |
| 4, maker orders | 6 (3 of hours, 3 of minutes) | an execution measure, no choice of days |
| 4, small trades left out | 3 | 3 (figures shown together) |
| 4, sizing by swing | 2 | 2 |
| Pool hindsight | 1 rule, 1 other bar shown | - |

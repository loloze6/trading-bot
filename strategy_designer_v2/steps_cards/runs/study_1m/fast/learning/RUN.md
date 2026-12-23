# Direction 2, learning: state

**2026-12-24, 00:15 Paris. A first model passes the bar to 2021, by a lot. Nothing after 2021 has been read. Asked: the study session's yes for the one final read (`final.py read`).**

## What it is
Every hour, for each coin, a model taught on the past only weighs 40 signals made from prices and volumes, and says how large the move of the next 4 hours will be and which way. The bot enters when the expected gain passes the 19 bps of going in and out, and leaves when the expected way changes. Rules and settings: `walk.py`'s header, committed before the results. No number was tuned.

## First table (2018-04 to 2021-12, after 9.5 bps a side and funding; all of it in `results/table.md`)
| Model, hours ahead | Sharpe on Binance's prices (t) | On Kraken's (t) | Kraken, 1 hour late | Passes |
|---|---|---|---|---|
| linear 1 / 4 / 8 / 24 | 2.31 / 2.15 / 1.31 / -1.18 | 0.73 / 0.95 / 0.61 / -0.92 | -0.57 / 0.17 / 0.25 / -0.99 | none (t on Kraken at most 1.8) |
| trees 1 | 3.32 (6.4) | 1.73 (3.4) | 1.19 | yes |
| **trees 4** | **3.82 (7.4)** | **3.03 (5.9)** | **2.80** | **yes: the candidate** |
| trees 8 | 2.30 (4.5) | 1.82 (3.5) | 1.87 | yes |
| trees 24 | -0.12 | -0.17 | -0.32 | no |

**Size** is well said (rank correlation 0.36 to 0.47; the largest fifth caught 41 to 48 times in 100, chance 20), but the last 24 hours' swing alone does nearly as well (39 to 46). **Way** is hardly said (4 hours: right 53.6 of 100, 58.2 on the tenth it expects most of), and that is enough.

## Trying to break it (`doubt.py`, `doubt2.py`, `seeds.py`: checks, nothing chosen on them)
| Doubt | Answer |
|---|---|
| A leak | everything rebuilt from data ending 2021-02-10: 56,091 sayings, difference 0 |
| Clocks of the two venues | same hour (correlation 0.95 to 0.99, neighbours about -0.03) |
| The judge | recomputed another way: 3.84 against 3.82 |
| Random signs | the trees lose at the four horizons (Sharpe -1.2 to -2.9), and so do the linear ones |
| Only coins that survived | longs 3.23, shorts 1.87, holding all 0.94; all 20 coins earn |
| A few days | without the best 20: 3.13; every half-year above 1.1 |
| Luck of the seed | three other seeds: 4.00, 3.99, 3.92 (one hour late 2.86 to 3.00) |
| One family of signals | without the calendar 3.93, the market 3.15, volumes 3.88, the coin's own moves 2.94 |

## What is weak
- It lives on speed: Sharpe 2.9 one hour late, 0.9 two hours late, 0 at three (Binance).
- At 20 bps a side it falls to 1.16, at 15 to 2.44.
- Much of it is one bet on all coins at once (that bet alone: 2.59), and its worst fall at full size is 45 %.
- 2018 on Kraken: 0.97.
- The 25 coins are those we know lived on.
- To 2021 the prices are spot's, not the perpetual's.

## Variants: 15
8 (2 models x 4 horizons), and counted to be strict the 4 cut signal sets and 3 seeds looked at. Bar for up to 30: t 2.9.

## Not looked at
Other coins as teachers (308 fetched), several horizons together, retraining rhythm, the other directions' signals, 15 minutes. Whether the bot's host can read Binance's hours: without volumes the result is the same, so Kraken's own prices may do; not tested.

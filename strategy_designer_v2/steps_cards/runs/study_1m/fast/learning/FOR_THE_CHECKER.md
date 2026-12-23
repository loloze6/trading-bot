# `learning_trees_4h`: what is needed to rebuild it without my code (to 2021-12-31 only)

**Prices.** Binance spot, USDT pairs, 1-hour candles (data.binance.vision, monthly files), 2017-08-17 04:00 to 2021-12-31 23:00 UTC, the 25 coins of `fast.COINS`; 20 have prices by then. A missing close repeats the last one for at most 6 hours.
**Usual move** s = spread (standard deviation) of the last 720 hourly log moves, at least 480 present, never under 0.0001.
**Signals**, 40, at each hour's close, from that hour and before: `signals.py`'s `build`, one line each. (`doubt2.py`: any one family can go and the result stays, so small differences of definition should not matter.)
**Outcome taught** = log move of the next 4 hours / (s x 2).
**Two models**, LightGBM (settings in `walk.py`'s header):
1. size: taught on the outcome's absolute value, cut at 5; what it says is never under 0.1.
2. way: taught on outcome / size said on the same rows, cut at -4 and 4.

**Walk.** A new pair of models at each quarter's first hour, from 2018-04-01. Taught on every hour and coin before (quarter's start - 8 hours), a coin's first 720 hours left out. Used for that quarter.
**Expected gain** = s x 2 x size said x way said; none before a coin's 2,160th hour.
**Position**, decided at each hour's close, earning from the next hour, one unit a coin: out and |expected gain| above 0.0019: enter its way. In: leave when the expected gain has the other sign (or is missing); go straight to the other way if it is also above 0.0019.
**Money.** Equal parts over the coins open that hour; 9.5 bps on every dollar traded; funding.

| To find again, 2018-04 to 2021-12 | Kraken spot's closes | Binance's closes |
|---|---|---|
| Sharpe, t | 3.01, 5.84 | 3.80, 7.36 |
| One hour late | 2.82 | 2.88 |
| At double cost | 0.86 | 1.39 |
| Trades a day | 21.8 | 26.5 |
| Filled at a price one could have: Sharpe, t | first trade after the signal: 3.25, 6.29 | average of minute 1: 3.68, 7.14 |

Daily gains: `results/trees_4h_kraken_daily_to_2021.csv.gz`, `results/trees_4h_binance_daily_to_2021.csv.gz` (written by `final.py dry`). My commands: `fetch_hours.py`, then `walk.py run trees 4 real`; `final.py dry` gives both columns.

**Where I would attack first:** outcomes that overlap the start of a quarter; hours missing on one venue (a position is kept through them); the cost (20 bps a side leaves little: `results/had.md`); the 25 coins chosen knowing they lived; spot's prices standing for the perpetual's.

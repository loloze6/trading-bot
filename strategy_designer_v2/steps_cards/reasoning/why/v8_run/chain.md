# Why, ../../trading-bot/portfolios/v8_24coins/portfolio.json (explore half, 2174 days, 19 coins)

## The chain, short

1. **Why does the portfolio lose money?** Because it is long when the market falls hard or falls: the side loses 331 points on those 668 days (the same in the falls that set the size: side -72).
2. **Why is it long when the market falls hard or falls?** Because its strategies keep 75% of their long exposure before those moves; 018-05.b1 (plunge in uptrend rebounds) and 001-01.a1.c1 (high rsi trend continuation) carry more than half of the loss there.
3. **Why do 018-05.b1 (plunge in uptrend rebounds), 001-01.a1.c1 (high rsi trend continuation) keep their position before those moves?** Because holding periods carry 159 of the 301 points lost there and signals 136; 018-05.b1: its 72-bar holding period (1h) keeps 0.9 of its bet before them (2016-2018 0.82, 2019-2021 0.95); 001-01.a1.c1: its rsi_mom signal (RSIPullbackComponent) keeps 0.86 of its bet before them (2016-2018 0.74, 2019-2021 1.01).

## The chain, with its counts

## Level 1

**Why does the portfolio lose money?** Because it is long when the market falls hard or falls: the side loses 330.9 points on those 668 days (all terms -301.0); on its 974 losing days it loses 462.6 points: side -404.9, coins chosen -45.8, costs and within-day -11.9; in the falls that set the size, 66.3 points: side -72.3, coins chosen +8.1, costs and within-day -2.1.

## Level 2

**Why is it long when the market falls hard or falls?** Because its strategies keep 75% of their long exposure before those moves (net exposure 0.120 against 0.159 before the opposite moves); the strategies carrying more than half of the loss there: 018-05.b1 (plunge in uptrend rebounds), 106.6 points, holds less before them but keeps 0.87 (t -2.3) [by half: 2016-2018: keeps 0.82, t -2.1; 2019-2021: keeps 0.91, t -1.3]; 001-01.a1.c1 (high rsi trend continuation), 96.2 points, holds less before them but keeps 0.87 (t -2.3) [by half: 2016-2018: keeps 0.74, t -3.1; 2019-2021: keeps 1.01, t +0.2].

## Level 3

**Why do 018-05.b1 (plunge in uptrend rebounds), 001-01.a1.c1 (high rsi trend continuation) keep their position before those moves?** Because of the 301.0 points lost in those moves, signals carry 136.2, holding periods carry 158.8, the trade gate carries 0.5, costs and within-day carry 5.5 (2016-2018: signals -58.9, holding -61.1; 2019-2021: signals -77.3, holding -97.6; in the falls that set the size: signals -39.6, holding -34.3). Strategy by strategy: 018-05.b1: its holding period (72 bars of 1h) carries 88.1 of its 106.6 points and holds as much before them (keeps 0.90, t -1.7) [by half: 2016-2018: keeps 0.82, t -1.9; 2019-2021: keeps 0.95, t -0.6]; 001-01.a1.c1: its component rsi_mom (RSIPullbackComponent: period 14, long_only False; acts in every market) carries 95.2 of its 96.2 points and holds less before them but keeps 0.86 (t -2.3) [by half: 2016-2018: keeps 0.74, t -3.1; 2019-2021: keeps 1.01, t +0.2].

Stop: names elements of the config (a component, the holding period, the trade gate).

## Measures

### Level 1: the portfolio by what the market did (points)

| Market | Days | Points | Side held | Coins chosen | Costs, within-day | Net exposure per day |
|---|---|---|---|---|---|---|
| fell hard | 263 | -210.40 | -218.31 | +16.15 | -8.24 | 0.1086 |
| fell | 405 | -90.59 | -112.54 | +19.26 | +2.69 | 0.1266 |
| flat | 627 | +23.78 | +3.22 | +22.64 | -2.07 | 0.1587 |
| rose | 562 | +204.06 | +213.90 | -6.50 | -3.34 | 0.1585 |
| rose hard | 317 | +382.04 | +397.15 | -11.67 | -3.43 | 0.1604 |

In the falls that set the size:

| Market | Days | Points | Side held | Coins chosen | Costs, within-day | Net exposure per day |
|---|---|---|---|---|---|---|
| fell hard | 33 | -67.02 | -74.14 | +9.15 | -2.03 | 0.2482 |
| fell | 50 | -8.15 | -8.59 | +0.00 | +0.43 | 0.0774 |
| flat | 42 | +1.27 | +1.25 | +0.08 | -0.06 | 0.0578 |
| rose | 58 | +9.03 | +11.61 | -2.35 | -0.23 | 0.0765 |
| rose hard | 11 | -1.48 | -2.47 | +1.19 | -0.19 | -0.0277 |

### Level 2: each strategy before the costly moves against before the opposite moves

| Strategy | Points, all days | Points, costly moves | Position before costly | Position before opposite | Ratio | t |
|---|---|---|---|---|---|---|
| 018-05.b1 | +54.24 | -106.61 | 0.2038 | 0.2333 | 0.87 | -2.3 |
| 001-01.a1.c1 | +69.41 | -96.15 | 0.2304 | 0.2658 | 0.87 | -2.3 |
| 092-01.e1.e1.e1 | +27.28 | -52.84 | 0.1113 | 0.1136 | 0.98 | -0.3 |
| 031-01.g1.g1.g2.g1.d1 | +26.03 | -24.78 | 0.0554 | 0.0716 | 0.77 | -1.8 |
| 031-01.g1.g1.g1.g3 | +12.06 | -19.40 | 0.0208 | 0.0314 | 0.66 | -2.5 |
| 030-03.b1.b2.d1 | +11.26 | -12.28 | 0.0165 | 0.0304 | 0.54 | -3.4 |
| 031-01.g1 | +10.04 | -10.99 | 0.0228 | 0.0363 | 0.63 | -2.2 |
| 011-01.b2.b2.b1.d3.b1 | +9.35 | -8.11 | 0.0276 | 0.0378 | 0.73 | -1.6 |
| 067-02.b1.b1.d3 | +3.87 | -7.98 | 0.0188 | 0.0245 | 0.77 | -0.9 |
| 077-01.b1 | +6.92 | -3.73 | 0.0032 | 0.0077 | 0.42 | -2.5 |
| 026-03.d3.d1.d1 | +9.76 | +0.39 | 0.012 | 0.0177 | 0.68 | -0.8 |
| 026-04.b2.d1.d2.d2 | +1.58 | +2.81 | -0.005 | -0.0051 | 0.98 | 0.1 |
| 011-01.b2.b1.d1 | +5.95 | +2.86 | -0.0036 | 0.0007 | -5.25 | -0.6 |
| 032-01.b1.b1.e2.d1.d1.d2 | +48.62 | +5.05 | 0.0104 | 0.0469 | 0.22 | -2.1 |
| 074-01.b1.d2 | +12.51 | +30.77 | -0.0255 | -0.0122 | 2.1 | -3.5 |

### Level 3: the loss in the costly moves by part (points)

- 018-05.b1: points -106.61, plunge -20.81, hold -88.14, gate -0.50, costs and within-day +2.84
- 001-01.a1.c1: points -96.15, rsi_mom -95.24, hold +0.00, gate +0.02, costs and within-day -0.92
- 092-01.e1.e1.e1: points -52.84, run_len -1.94, hold -50.27, gate -0.64, costs and within-day +0.02
- 031-01.g1.g1.g2.g1.d1: points -24.78, rise14 -14.70, hold -9.58, gate +0.14, costs and within-day -0.63
- 031-01.g1.g1.g1.g3: points -19.40, fall -18.97, hold +0.00, gate +0.24, costs and within-day -0.66
- 030-03.b1.b2.d1: points -12.28, loc_low -11.95, hold +0.00, gate +0.36, costs and within-day -0.69
- 031-01.g1: points -10.99, week_ret -10.51, hold +0.00, gate +0.09, costs and within-day -0.57
- 011-01.b2.b2.b1.d3.b1: points -8.11, wkend_fall -2.54, hold -5.44, gate +0.09, costs and within-day -0.22
- 067-02.b1.b1.d3: points -7.98, month_move -8.55, hold -1.44, gate +2.11, costs and within-day -0.10
- 077-01.b1: points -3.73, width_vs_swing -3.44, hold +0.00, gate -0.00, costs and within-day -0.28
- 026-03.d3.d1.d1: points +0.39, sat +0.27, week +1.29, hold +0.12, gate -1.06, costs and within-day -0.23
- 026-04.b2.d1.d2.d2: points +2.81, weekend_fall +4.70, hold +0.13, gate -0.13, costs and within-day -1.89
- 011-01.b2.b1.d1: points +2.86, weekend_move +3.71, hold -0.14, gate -0.03, costs and within-day -0.68
- 032-01.b1.b1.e2.d1.d1.d2: points +5.05, scaled_move +10.85, hold -4.01, gate -0.94, costs and within-day -0.85
- 074-01.b1.d2: points +30.77, run_depth +17.78, ret20 +13.89, hold +0.00, gate -0.22, costs and within-day -0.68

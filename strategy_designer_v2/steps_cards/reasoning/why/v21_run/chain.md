# Why, runs/reasoning_layer_v2_test/portfolios/v21_24coins.json (explore half, 2174 days, 19 coins)

## The chain, short

1. **Why does the portfolio lose money?** Because it is long when the market falls hard or falls: the side loses 352 points on those 668 days (the same in the falls that set the size: side -72).
2. **Why is it long when the market falls hard or falls?** Because its strategies keep 77% of their long exposure before those moves; 018-05.b1 (plunge in uptrend rebounds) and 001-01.a1.c1 (high rsi trend continuation) carry more than half of the loss there.
3. **Why do 018-05.b1 (plunge in uptrend rebounds), 001-01.a1.c1 (high rsi trend continuation) keep their position before those moves?** Because holding periods carry 177 of the 324 points lost there and signals 137; 018-05.b1: its 72-bar holding period (1h) keeps 0.9 of its bet before them (2016-2018 0.82, 2019-2021 0.95); 001-01.a1.c1: its rsi_mom signal (RSIPullbackComponent) keeps 0.86 of its bet before them (2016-2018 0.74, 2019-2021 1.01).

## The chain, with its counts

## Level 1

**Why does the portfolio lose money?** Because it is long when the market falls hard or falls: the side loses 352.3 points on those 668 days (all terms -323.6); on its 990 losing days it loses 473.2 points: side -408.7, coins chosen -42.5, costs and within-day -22.0; in the falls that set the size, 62.9 points: side -71.7, coins chosen +7.7, costs and within-day +1.2.

## Level 2

**Why is it long when the market falls hard or falls?** Because its strategies keep 77% of their long exposure before those moves (net exposure 0.128 against 0.166 before the opposite moves); the strategies carrying more than half of the loss there: 018-05.b1 (plunge in uptrend rebounds), 96.9 points, holds less before them but keeps 0.87 (t -2.3) [by half: 2016-2018: keeps 0.82, t -2.1; 2019-2021: keeps 0.91, t -1.3]; 001-01.a1.c1 (high rsi trend continuation), 87.0 points, holds less before them but keeps 0.87 (t -2.3) [by half: 2016-2018: keeps 0.74, t -3.1; 2019-2021: keeps 1.01, t +0.2].

## Level 3

**Why do 018-05.b1 (plunge in uptrend rebounds), 001-01.a1.c1 (high rsi trend continuation) keep their position before those moves?** Because of the 323.6 points lost in those moves, signals carry 137.3, holding periods carry 176.9, the trade gate adds 0.8, costs and within-day carry 10.2 (2016-2018: signals -58.2, holding -69.5; 2019-2021: signals -79.1, holding -107.4; in the falls that set the size: signals -39.6, holding -36.9). Strategy by strategy: 018-05.b1: its holding period (72 bars of 1h) carries 80.2 of its 96.9 points and holds as much before them (keeps 0.90, t -1.7) [by half: 2016-2018: keeps 0.82, t -1.9; 2019-2021: keeps 0.95, t -0.6]; 001-01.a1.c1: its component rsi_mom (RSIPullbackComponent: period 14, long_only False; acts in every market) carries 86.2 of its 87.0 points and holds less before them but keeps 0.86 (t -2.3) [by half: 2016-2018: keeps 0.74, t -3.1; 2019-2021: keeps 1.01, t +0.2].

Stop: names elements of the config (a component, the holding period, the trade gate).

## Measures

### Level 1: the portfolio by what the market did (points)

| Market | Days | Points | Side held | Coins chosen | Costs, within-day | Net exposure per day |
|---|---|---|---|---|---|---|
| fell hard | 263 | -222.32 | -229.71 | +17.26 | -9.87 | 0.1138 |
| fell | 405 | -101.28 | -122.59 | +21.61 | -0.30 | 0.1372 |
| flat | 627 | +23.51 | +2.86 | +22.68 | -2.03 | 0.1661 |
| rose | 562 | +210.37 | +225.55 | -8.15 | -7.03 | 0.1668 |
| rose hard | 317 | +394.81 | +409.05 | -15.44 | +1.20 | 0.1659 |

In the falls that set the size:

| Market | Days | Points | Side held | Coins chosen | Costs, within-day | Net exposure per day |
|---|---|---|---|---|---|---|
| fell hard | 33 | -64.78 | -74.18 | +8.95 | +0.45 | 0.2483 |
| fell | 53 | -10.28 | -10.95 | +0.03 | +0.64 | 0.0914 |
| flat | 43 | +1.07 | +1.13 | +0.47 | -0.53 | 0.072 |
| rose | 59 | +11.62 | +13.63 | -2.54 | +0.53 | 0.088 |
| rose hard | 11 | -0.52 | -1.36 | +0.75 | +0.09 | -0.0076 |

### Level 2: each strategy before the costly moves against before the opposite moves

| Strategy | Points, all days | Points, costly moves | Position before costly | Position before opposite | Ratio | t |
|---|---|---|---|---|---|---|
| 018-05.b1 | +48.85 | -96.93 | 0.2038 | 0.2333 | 0.87 | -2.3 |
| 001-01.a1.c1 | +62.19 | -87.01 | 0.2304 | 0.2658 | 0.87 | -2.3 |
| 092-01.e1.e1.e1 | +24.64 | -47.82 | 0.1113 | 0.1136 | 0.98 | -0.3 |
| 028-04.b1 | +23.91 | -47.33 | 0.1387 | 0.1473 | 0.94 | -0.8 |
| 031-01.g1.g1.g2.g1.d1 | +23.57 | -22.38 | 0.0554 | 0.0716 | 0.77 | -1.8 |
| 031-01.g1.g1.g1.g3 | +10.63 | -17.10 | 0.0208 | 0.0314 | 0.66 | -2.5 |
| 030-03.b1.b2.d1 | +10.16 | -11.12 | 0.0165 | 0.0304 | 0.54 | -3.4 |
| 031-01.g1 | +9.04 | -9.96 | 0.0228 | 0.0363 | 0.63 | -2.2 |
| 103-02.g1.d1.b1 | +1.71 | -7.48 | 0.0219 | 0.0261 | 0.84 | -1.1 |
| 011-01.b2.b2.b1.d3.b1 | +8.44 | -7.30 | 0.0276 | 0.0378 | 0.73 | -1.6 |
| 067-02.b1.b1.d3 | +3.12 | -6.53 | 0.0188 | 0.0245 | 0.77 | -0.9 |
| 077-01.b1 | +6.86 | -3.72 | 0.0032 | 0.0077 | 0.42 | -2.5 |
| 026-03.d3.d1.d1 | +8.82 | +0.35 | 0.012 | 0.0177 | 0.68 | -0.8 |
| 011-01.b2.b1.d1 | +5.58 | +2.60 | -0.0036 | 0.0007 | -5.25 | -0.6 |
| 026-04.b2.d1.d2.d2 | +1.57 | +2.80 | -0.005 | -0.0051 | 0.98 | 0.1 |
| 032-01.b1.b1.e2.d1.d1.d2 | +43.76 | +4.70 | 0.0104 | 0.0469 | 0.22 | -2.1 |
| 074-01.b1.d2 | +12.24 | +30.65 | -0.0255 | -0.0122 | 2.1 | -3.5 |

### Level 3: the loss in the costly moves by part (points)

- 018-05.b1: points -96.93, plunge -18.83, hold -80.21, gate -0.47, costs and within-day +2.58
- 001-01.a1.c1: points -87.01, rsi_mom -86.19, hold +0.00, gate +0.02, costs and within-day -0.84
- 092-01.e1.e1.e1: points -47.82, run_len -1.75, hold -45.47, gate -0.59, costs and within-day -0.01
- 028-04.b1: points -47.33, dip_in_rise -10.91, hold -32.09, gate +0.28, costs and within-day -4.62
- 031-01.g1.g1.g2.g1.d1: points -22.38, rise14 -13.29, hold -8.64, gate +0.13, costs and within-day -0.58
- 031-01.g1.g1.g1.g3: points -17.10, fall -16.72, hold +0.00, gate +0.21, costs and within-day -0.59
- 030-03.b1.b2.d1: points -11.12, loc_low -10.82, hold +0.00, gate +0.33, costs and within-day -0.64
- 031-01.g1: points -9.96, week_ret -9.52, hold +0.00, gate +0.08, costs and within-day -0.52
- 103-02.g1.d1.b1: points -7.48, wide_day -7.56, hold -0.92, gate +1.16, costs and within-day -0.16
- 011-01.b2.b2.b1.d3.b1: points -7.30, wkend_fall -2.27, hold -4.91, gate +0.08, costs and within-day -0.20
- 067-02.b1.b1.d3: points -6.53, month_move -6.93, hold -1.21, gate +1.69, costs and within-day -0.08
- 077-01.b1: points -3.72, width_vs_swing -3.44, hold +0.00, gate -0.00, costs and within-day -0.28
- 026-03.d3.d1.d1: points +0.35, sat +0.24, week +1.15, hold +0.11, gate -0.94, costs and within-day -0.21
- 011-01.b2.b1.d1: points +2.60, weekend_move +3.31, hold -0.07, gate -0.03, costs and within-day -0.62
- 026-04.b2.d1.d2.d2: points +2.80, weekend_fall +4.72, hold +0.13, gate -0.13, costs and within-day -1.93
- 032-01.b1.b1.e2.d1.d1.d2: points +4.70, scaled_move +9.97, hold -3.65, gate -0.84, costs and within-day -0.78
- 074-01.b1.d2: points +30.65, run_depth +17.73, ret20 +13.83, hold +0.00, gate -0.22, costs and within-day -0.69

# Why, runs/reasoning_layer_v2_test/portfolios/v24_24coins.json (explore half, 2174 days, 19 coins)

## The chain, short

1. **Why does the portfolio lose money?** Because it is long when the market falls hard or falls: the side loses 357 points on those 668 days (the same in the falls that set the size: side -71).
2. **Why is it long when the market falls hard or falls?** Because its strategies keep 77% of their long exposure before those moves; 018-05.b1 (plunge in uptrend rebounds) and 001-01.a1.c1 (high rsi trend continuation) and 092-01.e1.e1.e1 (long run pause continues) carry more than half of the loss there.
3. **Why do 018-05.b1 (plunge in uptrend rebounds), 001-01.a1.c1 (high rsi trend continuation), 092-01.e1.e1.e1 (long run pause continues) keep their position before those moves?** Because holding periods carry 179 of the 328 points lost there and signals 139; 018-05.b1: its 72-bar holding period (1h) keeps 0.9 of its bet before them (2016-2018 0.82, 2019-2021 0.95); 001-01.a1.c1: its rsi_mom signal (RSIPullbackComponent) keeps 0.86 of its bet before them (2016-2018 0.74, 2019-2021 1.01); 092-01.e1.e1.e1: its 18-bar holding period (4h) keeps 0.97 of its bet before them (2016-2018 0.94, 2019-2021 1.01).

## The chain, with its counts

## Level 1

**Why does the portfolio lose money?** Because it is long when the market falls hard or falls: the side loses 356.8 points on those 668 days (all terms -328.0); on its 994 losing days it loses 475.0 points: side -410.1, coins chosen -43.0, costs and within-day -21.9; in the falls that set the size, 62.6 points: side -71.4, coins chosen +7.6, costs and within-day +1.2.

## Level 2

**Why is it long when the market falls hard or falls?** Because its strategies keep 77% of their long exposure before those moves (net exposure 0.130 against 0.169 before the opposite moves); the strategies carrying more than half of the loss there: 018-05.b1 (plunge in uptrend rebounds), 96.4 points, holds less before them but keeps 0.87 (t -2.3) [by half: 2016-2018: keeps 0.82, t -2.1; 2019-2021: keeps 0.91, t -1.3]; 001-01.a1.c1 (high rsi trend continuation), 86.5 points, holds less before them but keeps 0.87 (t -2.3) [by half: 2016-2018: keeps 0.74, t -3.1; 2019-2021: keeps 1.01, t +0.2]; 092-01.e1.e1.e1 (long run pause continues), 47.5 points, holds as much before them (keeps 0.98, t -0.3) [by half: 2016-2018: keeps 0.95, t -0.4; 2019-2021: keeps 1.00, t +0.0].

## Level 3

**Why do 018-05.b1 (plunge in uptrend rebounds), 001-01.a1.c1 (high rsi trend continuation), 092-01.e1.e1.e1 (long run pause continues) keep their position before those moves?** Because of the 328.0 points lost in those moves, signals carry 139.0, holding periods carry 179.5, the trade gate adds 0.7, costs and within-day carry 10.2 (2016-2018: signals -57.9, holding -69.5; 2019-2021: signals -81.1, holding -109.9; in the falls that set the size: signals -39.4, holding -36.7). Strategy by strategy: 018-05.b1: its holding period (72 bars of 1h) carries 79.8 of its 96.4 points and holds as much before them (keeps 0.90, t -1.7) [by half: 2016-2018: keeps 0.82, t -1.9; 2019-2021: keeps 0.95, t -0.6]; 001-01.a1.c1: its component rsi_mom (RSIPullbackComponent: period 14, long_only False; acts in every market) carries 85.7 of its 86.5 points and holds less before them but keeps 0.86 (t -2.3) [by half: 2016-2018: keeps 0.74, t -3.1; 2019-2021: keeps 1.01, t +0.2]; 092-01.e1.e1.e1: its holding period (18 bars of 4h) carries 45.2 of its 47.5 points and holds as much before them (keeps 0.97, t -0.4) [by half: 2016-2018: keeps 0.94, t -0.5; 2019-2021: keeps 1.01, t +0.1].

Stop: names elements of the config (a component, the holding period, the trade gate).

## Measures

### Level 1: the portfolio by what the market did (points)

| Market | Days | Points | Side held | Coins chosen | Costs, within-day | Net exposure per day |
|---|---|---|---|---|---|---|
| fell hard | 263 | -223.88 | -231.32 | +17.29 | -9.85 | 0.1148 |
| fell | 405 | -104.10 | -125.44 | +21.69 | -0.36 | 0.1401 |
| flat | 627 | +23.32 | +3.24 | +22.14 | -2.07 | 0.1687 |
| rose | 562 | +213.31 | +229.08 | -8.75 | -7.02 | 0.169 |
| rose hard | 317 | +398.25 | +413.35 | -16.29 | +1.19 | 0.1679 |

In the falls that set the size:

| Market | Days | Points | Side held | Coins chosen | Costs, within-day | Net exposure per day |
|---|---|---|---|---|---|---|
| fell hard | 33 | -64.45 | -73.85 | +8.95 | +0.44 | 0.2474 |
| fell | 53 | -10.27 | -10.96 | +0.06 | +0.64 | 0.0914 |
| flat | 43 | +1.06 | +1.12 | +0.47 | -0.53 | 0.0731 |
| rose | 59 | +11.56 | +13.59 | -2.55 | +0.52 | 0.0878 |
| rose hard | 11 | -0.49 | -1.26 | +0.68 | +0.09 | -0.0056 |

### Level 2: each strategy before the costly moves against before the opposite moves

| Strategy | Points, all days | Points, costly moves | Position before costly | Position before opposite | Ratio | t |
|---|---|---|---|---|---|---|
| 018-05.b1 | +48.61 | -96.40 | 0.2038 | 0.2333 | 0.87 | -2.3 |
| 001-01.a1.c1 | +61.81 | -86.52 | 0.2304 | 0.2658 | 0.87 | -2.3 |
| 092-01.e1.e1.e1 | +24.50 | -47.55 | 0.1113 | 0.1136 | 0.98 | -0.3 |
| 028-04.b1 | +23.75 | -47.08 | 0.1387 | 0.1473 | 0.94 | -0.8 |
| 031-01.g1.g1.g2.g1.d1 | +23.44 | -22.25 | 0.0554 | 0.0716 | 0.77 | -1.8 |
| 031-01.g1.g1.g1.g3 | +10.56 | -17.00 | 0.0208 | 0.0314 | 0.66 | -2.5 |
| 030-03.b1.b2.d1 | +10.11 | -11.05 | 0.0165 | 0.0304 | 0.54 | -3.4 |
| 031-01.g1 | +9.00 | -9.91 | 0.0228 | 0.0363 | 0.63 | -2.2 |
| 103-02.g1.d1.b1 | +1.70 | -7.44 | 0.0219 | 0.0261 | 0.84 | -1.1 |
| 011-01.b2.b2.b1.d3.b1 | +8.39 | -7.26 | 0.0276 | 0.0378 | 0.73 | -1.6 |
| 067-02.b1.b1.d3 | +3.11 | -6.49 | 0.0188 | 0.0245 | 0.77 | -0.9 |
| 122-02.d1 | +3.51 | -6.13 | 0.0198 | 0.0223 | 0.89 | -0.7 |
| 077-01.b1 | +6.84 | -3.70 | 0.0032 | 0.0077 | 0.42 | -2.5 |
| 026-03.d3.d1.d1 | +8.77 | +0.34 | 0.012 | 0.0177 | 0.68 | -0.8 |
| 011-01.b2.b1.d1 | +5.56 | +2.59 | -0.0036 | 0.0007 | -5.25 | -0.6 |
| 026-04.b2.d1.d2.d2 | +1.56 | +2.78 | -0.005 | -0.0051 | 0.98 | 0.1 |
| 032-01.b1.b1.e2.d1.d1.d2 | +43.50 | +4.62 | 0.0104 | 0.0469 | 0.22 | -2.1 |
| 074-01.b1.d2 | +12.17 | +30.47 | -0.0255 | -0.0122 | 2.1 | -3.5 |

### Level 3: the loss in the costly moves by part (points)

- 018-05.b1: points -96.40, plunge -18.72, hold -79.78, gate -0.47, costs and within-day +2.57
- 001-01.a1.c1: points -86.52, rsi_mom -85.71, hold +0.00, gate +0.02, costs and within-day -0.84
- 092-01.e1.e1.e1: points -47.55, run_len -1.74, hold -45.21, gate -0.58, costs and within-day -0.02
- 028-04.b1: points -47.08, dip_in_rise -10.85, hold -31.92, gate +0.28, costs and within-day -4.60
- 031-01.g1.g1.g2.g1.d1: points -22.25, rise14 -13.22, hold -8.59, gate +0.13, costs and within-day -0.57
- 031-01.g1.g1.g1.g3: points -17.00, fall -16.62, hold +0.00, gate +0.21, costs and within-day -0.59
- 030-03.b1.b2.d1: points -11.05, loc_low -10.74, hold +0.00, gate +0.33, costs and within-day -0.63
- 031-01.g1: points -9.91, week_ret -9.47, hold +0.00, gate +0.08, costs and within-day -0.52
- 103-02.g1.d1.b1: points -7.44, wide_day -7.52, hold -0.92, gate +1.15, costs and within-day -0.15
- 011-01.b2.b2.b1.d3.b1: points -7.26, wkend_fall -2.26, hold -4.88, gate +0.08, costs and within-day -0.20
- 067-02.b1.b1.d3: points -6.49, month_move -6.89, hold -1.20, gate +1.69, costs and within-day -0.08
- 122-02.d1: points -6.13, leg_burst -2.49, hold -3.51, gate -0.05, costs and within-day -0.09
- 077-01.b1: points -3.70, width_vs_swing -3.42, hold +0.00, gate -0.00, costs and within-day -0.28
- 026-03.d3.d1.d1: points +0.34, sat +0.24, week +1.14, hold +0.11, gate -0.93, costs and within-day -0.21
- 011-01.b2.b1.d1: points +2.59, weekend_move +3.30, hold -0.06, gate -0.03, costs and within-day -0.62
- 026-04.b2.d1.d2.d2: points +2.78, weekend_fall +4.70, hold +0.13, gate -0.13, costs and within-day -1.92
- 032-01.b1.b1.e2.d1.d1.d2: points +4.62, scaled_move +9.88, hold -3.65, gate -0.84, costs and within-day -0.77
- 074-01.b1.d2: points +30.47, run_depth +17.63, ret20 +13.75, hold +0.00, gate -0.22, costs and within-day -0.69

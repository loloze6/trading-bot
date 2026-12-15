# Why, runs/reasoning_layer_v2_test/portfolios/v14_24coins.json (explore half, 2174 days, 19 coins)

## The chain, short

1. **Why does the portfolio lose money?** Because it is long when the market falls hard or falls: the side loses 337 points on those 668 days (the same in the falls that set the size: side -72).
2. **Why is it long when the market falls hard or falls?** Because its strategies keep 76% of their long exposure before those moves; 018-05.b1 (plunge in uptrend rebounds) and 001-01.a1.c1 (high rsi trend continuation) carry more than half of the loss there.
3. **Why do 018-05.b1 (plunge in uptrend rebounds), 001-01.a1.c1 (high rsi trend continuation) keep their position before those moves?** Because holding periods carry 159 of the 306 points lost there and signals 141; 018-05.b1: its 72-bar holding period (1h) keeps 0.9 of its bet before them (2016-2018 0.82, 2019-2021 0.95); 001-01.a1.c1: its rsi_mom signal (RSIPullbackComponent) keeps 0.86 of its bet before them (2016-2018 0.74, 2019-2021 1.01).

## The chain, with its counts

## Level 1

**Why does the portfolio lose money?** Because it is long when the market falls hard or falls: the side loses 337.4 points on those 668 days (all terms -306.0); on its 978 losing days it loses 459.1 points: side -403.6, coins chosen -43.6, costs and within-day -11.9; in the falls that set the size, 66.3 points: side -71.7, coins chosen +7.5, costs and within-day -2.1.

## Level 2

**Why is it long when the market falls hard or falls?** Because its strategies keep 76% of their long exposure before those moves (net exposure 0.122 against 0.161 before the opposite moves); the strategies carrying more than half of the loss there: 018-05.b1 (plunge in uptrend rebounds), 103.6 points, holds less before them but keeps 0.87 (t -2.3) [by half: 2016-2018: keeps 0.82, t -2.1; 2019-2021: keeps 0.91, t -1.3]; 001-01.a1.c1 (high rsi trend continuation), 93.4 points, holds less before them but keeps 0.87 (t -2.3) [by half: 2016-2018: keeps 0.74, t -3.1; 2019-2021: keeps 1.01, t +0.2].

## Level 3

**Why do 018-05.b1 (plunge in uptrend rebounds), 001-01.a1.c1 (high rsi trend continuation) keep their position before those moves?** Because of the 306.0 points lost in those moves, signals carry 141.4, holding periods carry 159.3, the trade gate adds 0.4, costs and within-day carry 5.7 (2016-2018: signals -60.3, holding -60.4; 2019-2021: signals -81.1, holding -99.0; in the falls that set the size: signals -42.4, holding -33.9). Strategy by strategy: 018-05.b1: its holding period (72 bars of 1h) carries 85.6 of its 103.6 points and holds as much before them (keeps 0.90, t -1.7) [by half: 2016-2018: keeps 0.82, t -1.9; 2019-2021: keeps 0.95, t -0.6]; 001-01.a1.c1: its component rsi_mom (RSIPullbackComponent: period 14, long_only False; acts in every market) carries 92.6 of its 93.4 points and holds less before them but keeps 0.86 (t -2.3) [by half: 2016-2018: keeps 0.74, t -3.1; 2019-2021: keeps 1.01, t +0.2].

Stop: names elements of the config (a component, the holding period, the trade gate).

## Measures

### Level 1: the portfolio by what the market did (points)

| Market | Days | Points | Side held | Coins chosen | Costs, within-day | Net exposure per day |
|---|---|---|---|---|---|---|
| fell hard | 263 | -213.21 | -222.04 | +16.98 | -8.15 | 0.1104 |
| fell | 405 | -92.77 | -115.39 | +20.16 | +2.46 | 0.1294 |
| flat | 627 | +23.45 | +3.42 | +22.20 | -2.17 | 0.1606 |
| rose | 562 | +206.00 | +216.87 | -7.47 | -3.39 | 0.1604 |
| rose hard | 317 | +383.35 | +401.52 | -14.73 | -3.44 | 0.163 |

In the falls that set the size:

| Market | Days | Points | Side held | Coins chosen | Costs, within-day | Net exposure per day |
|---|---|---|---|---|---|---|
| fell hard | 32 | -69.01 | -75.99 | +9.09 | -2.11 | 0.2639 |
| fell | 49 | -8.54 | -9.17 | +0.18 | +0.45 | 0.0855 |
| flat | 41 | +1.37 | +1.21 | +0.22 | -0.06 | 0.0693 |
| rose | 53 | +10.98 | +14.19 | -2.99 | -0.21 | 0.0991 |
| rose hard | 11 | -1.10 | -1.91 | +1.00 | -0.19 | -0.0178 |

### Level 2: each strategy before the costly moves against before the opposite moves

| Strategy | Points, all days | Points, costly moves | Position before costly | Position before opposite | Ratio | t |
|---|---|---|---|---|---|---|
| 018-05.b1 | +52.71 | -103.59 | 0.2038 | 0.2333 | 0.87 | -2.3 |
| 001-01.a1.c1 | +67.86 | -93.43 | 0.2304 | 0.2658 | 0.87 | -2.3 |
| 092-01.e1.e1.e1 | +26.66 | -51.42 | 0.1113 | 0.1136 | 0.98 | -0.3 |
| 031-01.g1.g1.g2.g1.d1 | +25.36 | -24.08 | 0.0554 | 0.0716 | 0.77 | -1.8 |
| 031-01.g1.g1.g1.g3 | +11.72 | -18.97 | 0.0208 | 0.0314 | 0.66 | -2.5 |
| 030-03.b1.b2.d1 | +10.96 | -11.97 | 0.0165 | 0.0304 | 0.54 | -3.4 |
| 031-01.g1 | +9.81 | -10.68 | 0.0228 | 0.0363 | 0.63 | -2.2 |
| 103-02.g1.d1.b1 | +1.81 | -7.98 | 0.0219 | 0.0261 | 0.84 | -1.1 |
| 011-01.b2.b2.b1.d3.b1 | +9.16 | -7.90 | 0.0276 | 0.0378 | 0.73 | -1.6 |
| 067-02.b1.b1.d3 | +3.41 | -6.94 | 0.0188 | 0.0245 | 0.77 | -0.9 |
| 047-01.b1 | +4.15 | -6.30 | 0.0154 | 0.0187 | 0.83 | -1.0 |
| 077-01.b1 | +6.75 | -3.59 | 0.0032 | 0.0077 | 0.42 | -2.5 |
| 026-03.d3.d1.d1 | +9.56 | +0.40 | 0.012 | 0.0177 | 0.68 | -0.8 |
| 026-04.b2.d1.d2.d2 | +1.51 | +2.73 | -0.005 | -0.0051 | 0.98 | 0.1 |
| 011-01.b2.b1.d1 | +5.80 | +2.78 | -0.0036 | 0.0007 | -5.25 | -0.6 |
| 032-01.b1.b1.e2.d1.d1.d2 | +47.33 | +5.03 | 0.0104 | 0.0469 | 0.22 | -2.1 |
| 074-01.b1.d2 | +12.27 | +29.94 | -0.0255 | -0.0122 | 2.1 | -3.5 |

### Level 3: the loss in the costly moves by part (points)

- 018-05.b1: points -103.59, plunge -20.29, hold -85.59, gate -0.49, costs and within-day +2.77
- 001-01.a1.c1: points -93.43, rsi_mom -92.58, hold +0.00, gate +0.03, costs and within-day -0.89
- 092-01.e1.e1.e1: points -51.42, run_len -1.90, hold -48.90, gate -0.62, costs and within-day +0.00
- 031-01.g1.g1.g2.g1.d1: points -24.08, rise14 -14.28, hold -9.33, gate +0.14, costs and within-day -0.61
- 031-01.g1.g1.g1.g3: points -18.97, fall -18.56, hold +0.00, gate +0.23, costs and within-day -0.64
- 030-03.b1.b2.d1: points -11.97, loc_low -11.65, hold +0.00, gate +0.35, costs and within-day -0.67
- 031-01.g1: points -10.68, week_ret -10.22, hold +0.00, gate +0.09, costs and within-day -0.55
- 103-02.g1.d1.b1: points -7.98, wide_day -8.08, hold -0.97, gate +1.24, costs and within-day -0.16
- 011-01.b2.b2.b1.d3.b1: points -7.90, wkend_fall -2.48, hold -5.29, gate +0.09, costs and within-day -0.22
- 067-02.b1.b1.d3: points -6.94, month_move -7.42, hold -1.25, gate +1.81, costs and within-day -0.09
- 047-01.b1: points -6.30, scaled_fall -1.81, hold -4.22, gate -0.11, costs and within-day -0.17
- 077-01.b1: points -3.59, width_vs_swing -3.31, hold +0.00, gate -0.00, costs and within-day -0.27
- 026-03.d3.d1.d1: points +0.40, sat +0.27, week +1.26, hold +0.13, gate -1.03, costs and within-day -0.23
- 026-04.b2.d1.d2.d2: points +2.73, weekend_fall +4.57, hold +0.13, gate -0.13, costs and within-day -1.84
- 011-01.b2.b1.d1: points +2.78, weekend_move +3.63, hold -0.17, gate -0.03, costs and within-day -0.66
- 032-01.b1.b1.e2.d1.d1.d2: points +5.03, scaled_move +10.64, hold -3.87, gate -0.92, costs and within-day -0.82
- 074-01.b1.d2: points +29.94, run_depth +17.30, ret20 +13.51, hold +0.00, gate -0.22, costs and within-day -0.66

# Why, runs/reasoning_layer_v2_test/portfolios/v24_24coins.json (explore half, 2174 days, 19 coins)

## The chain

1. **Why does the portfolio lose money?** Because **it is long when the market falls hard or falls**.
   Counts: the side loses 360.2 points on those 668 days (the same in the falls that set the size: side -72.0); on its 993 losing days it loses 479.7 points: side -414.8, coins chosen -42.7, costs and within-day -22.2; in the falls that set the size, 63.1 points: side -72.0, coins chosen +7.7, costs and within-day +1.2.
2. **Why "it is long when the market falls hard or falls"?** Because **its strategies keep 77% of their long exposure before the market falls hard or falls**.
   Counts: net exposure 0.131 per day before those moves against 0.170 before the opposite moves (t -4.1); by half: 2016-2018 70%; 2019-2021 83%.
3. **Why "its strategies keep 77% of their long exposure before the market falls hard or falls"?** Because **of that exposure, 54% is held by holding periods, which keep 84% of it, 48% is held by signals, which keep 70% of it, -2% by the trade gate, which keeps 67%**.
   Counts: 2016-2018: signals keep 0.64, holding periods keep 0.78; 2019-2021: signals keep 0.77, holding periods keep 0.89; the loss in those moves: points -331.3, signals -140.3, holding periods -181.4, the trade gate +0.7, costs and within-day -10.3.
   Stop: names elements of the config: the signals (components) and the holding periods.

## Level 1: the portfolio by what the market did (points)

| Market | Days | Points | Side held | Coins chosen | Costs, within-day | Net exposure per day |
|---|---|---|---|---|---|---|
| fell hard | 263 | -226.11 | -233.56 | +17.38 | -9.94 | 0.1159 |
| fell | 405 | -105.18 | -126.63 | +21.81 | -0.36 | 0.1414 |
| flat | 627 | +23.47 | +3.28 | +22.29 | -2.10 | 0.1701 |
| rose | 562 | +215.30 | +231.18 | -8.82 | -7.06 | 0.1705 |
| rose hard | 317 | +402.54 | +417.35 | -16.01 | +1.20 | 0.1695 |

## Levels 2 and 3: the exposure before the costly moves, by kind

| | Before the costly moves | Before the opposite moves | Kept | t | Share |
|---|---|---|---|---|---|
| total | 0.1314 | 0.1701 | 0.77 | -4.1 | 1.0 |
| signals | 0.0629 | 0.0897 | 0.7 | -3.8 | 0.48 |
| holding periods | 0.0705 | 0.0834 | 0.84 | -2.9 | 0.54 |
| the trade gate | -0.002 | -0.003 | 0.67 | 1.0 | -0.02 |

## Every strategy (ordered by its share of the exposure before the costly moves)

| Strategy | Share | Kept | t | Points in the costly moves | Parts (share of its exposure, kept) | Holding period |
|---|---|---|---|---|---|---|
| 001-01.a1.c1 (high rsi trend continuation) | 0.272 | 0.87 | -2.3 | -87.38 | rsi_mom 1.01, 0.87; gate -0.01, 0.7 | None bars of 1d |
| 018-05.b1 (plunge in uptrend rebounds) | 0.268 | 0.88 | -2.3 | -97.43 | plunge 0.16, 0.76; hold 0.83, 0.9; gate 0.01, 1.43 | 72 bars of 1h |
| 092-01.e1.e1.e1 (long run pause continues) | 0.148 | 0.97 | -0.4 | -48.06 | run_len 0.06, 1.08; hold 0.93, 0.97; gate 0.01, 0.82 | 18 bars of 4h |
| 028-04.b1 (quiet dip in uptrend recovers) | 0.142 | 0.91 | -1.2 | -47.58 | dip_in_rise 0.22, 0.83; hold 0.78, 0.94 | 6 bars of 1h |
| 031-01.g1.g1.g2.g1.d1 (thursday rise into weekend) | 0.073 | 0.77 | -1.9 | -22.46 | rise14 0.58, 0.93; hold 0.43, 0.62; gate -0.01, 1.1 | 2 bars of 1d |
| 074-01.b1.d2 (run break fade steep slide) | -0.073 | 2.12 | -3.5 | +30.78 | run_depth 0.58, 2.11; ret20 0.42, 2.15; gate -0.01, 2.99 | 1 bars of 1d |
| 031-01.g1 (weekly gains carry into saturday) | 0.03 | 0.62 | -2.2 | -10.01 | week_ret 1.03, 0.62; gate -0.03, 0.46 | 1 bars of 1d |
| 031-01.g1.g1.g1.g3 (volatile down day next day rebound) | 0.027 | 0.68 | -2.1 | -17.15 | fall 1.03, 0.69; gate -0.03, 1.08 | 1 bars of 1d |
| 030-03.b1.b2.d1 (heavy volume bottom close rebound) | 0.022 | 0.54 | -3.3 | -11.15 | loc_low 1.03, 0.55; gate -0.03, 0.87 | 1 bars of 1d |
| 122-02.d1 (concentrated fall of real size) | 0.022 | 0.94 | -0.4 | -6.19 | leg_burst 0.48, 0.97; hold 0.52, 0.9 | 5 bars of 1d |
| 103-02.g1.d1.b1 (wide day lift more coins) | 0.021 | 0.87 | -0.8 | -7.52 | wide_day 1.11, 0.79; hold 0.22, 0.76; gate -0.33, 0.59 | 2 bars of 1d |
| 011-01.b2.b2.b1.d3.b1 (turbulent weekend fall rebound) | 0.02 | 0.71 | -1.7 | -7.33 | wkend_fall 0.19, 0.35; hold 0.77, 0.97 | 3 bars of 1d |
| 067-02.b1.b1.d3 (calm choppy month rise continues) | 0.019 | 0.82 | -0.7 | -6.54 | month_move 1.36, 0.94; hold 0.08, 0.82; gate -0.48, 1.29 | 7 bars of 1d |
| 026-04.b2.d1.d2.d2 (heavy weekend falls continue) | -0.014 | 0.96 | 0.1 | +2.80 | weekend_fall 0.95, 0.95; hold 0.05, 4.46 | 12 bars of 1h |
| 077-01.b1 (choppy agitated width graded rebound) | 0.012 | 0.41 | -2.3 | -3.74 | width_vs_swing 1.0, 0.41 | 1 bars of 1d |
| 026-03.d3.d1.d1 (saturday continuation with weekly trend) | 0.008 | 0.53 | -1.2 | +0.35 | sat 0.3, 0.58; week 0.2, 0.45; hold 0.5, 0.42; gate 0.1, -0.41 | 48 bars of 1h |
| 032-01.b1.b1.e2.d1.d1.d2 (calm chop continuation lean) | 0.008 | 0.16 | -2.2 | +4.70 | scaled_move 1.73, 0.79; hold -0.82, -0.21; gate 0.09, 2.61 | 7 bars of 1d |
| 011-01.b2.b1.d1 (weekend reversal in rising volatility) | -0.005 | 21.3 | -0.5 | +2.62 | weekend_move 1.57, -4.52; hold -0.71, -1.82 | 2 bars of 1d |

# Why, ../../trading-bot/portfolios/v8_24coins/portfolio.json (explore half, 2174 days, 19 coins)

## The chain

1. **Why does the portfolio lose money?** Because **it is long when the market falls hard or falls**.
   Counts: the side loses 334.2 points on those 668 days (the same in the falls that set the size: side -73.0); on its 974 losing days it loses 467.5 points: side -409.1, coins chosen -46.3, costs and within-day -12.1; in the falls that set the size, 67.0 points: side -73.0, coins chosen +8.1, costs and within-day -2.1.
2. **Why "it is long when the market falls hard or falls"?** Because **its strategies keep 75% of their long exposure before the market falls hard or falls**.
   Counts: net exposure 0.121 per day before those moves against 0.161 before the opposite moves (t -4.2); by half: 2016-2018 68%; 2019-2021 81%.
3. **Why "its strategies keep 75% of their long exposure before the market falls hard or falls"?** Because **of that exposure, 52% is held by signals, which keep 69% of it, 49% is held by holding periods, which keep 82% of it, -1% by the trade gate, which keeps 81%**.
   Counts: 2016-2018: signals keep 0.65, holding periods keep 0.75; 2019-2021: signals keep 0.74, holding periods keep 0.88; the loss in those moves: points -304.2, signals -137.5, holding periods -160.5, the trade gate -0.5, costs and within-day -5.6.
   Stop: names elements of the config: the signals (components) and the holding periods.

## Level 1: the portfolio by what the market did (points)

| Market | Days | Points | Side held | Coins chosen | Costs, within-day | Net exposure per day |
|---|---|---|---|---|---|---|
| fell hard | 263 | -212.64 | -220.54 | +16.23 | -8.33 | 0.1097 |
| fell | 405 | -91.56 | -113.65 | +19.37 | +2.72 | 0.1278 |
| flat | 627 | +23.96 | +3.26 | +22.79 | -2.09 | 0.1601 |
| rose | 562 | +206.08 | +215.96 | -6.53 | -3.35 | 0.1601 |
| rose hard | 317 | +386.45 | +401.26 | -11.34 | -3.47 | 0.1621 |

## Levels 2 and 3: the exposure before the costly moves, by kind

| | Before the costly moves | Before the opposite moves | Kept | t | Share |
|---|---|---|---|---|---|
| total | 0.1207 | 0.1608 | 0.75 | -4.2 | 1.0 |
| signals | 0.0624 | 0.0898 | 0.69 | -3.8 | 0.52 |
| holding periods | 0.0597 | 0.0728 | 0.82 | -2.9 | 0.49 |
| the trade gate | -0.0014 | -0.0018 | 0.81 | 0.4 | -0.01 |

## Every strategy (ordered by its share of the exposure before the costly moves)

| Strategy | Share | Kept | t | Points in the costly moves | Parts (share of its exposure, kept) | Holding period |
|---|---|---|---|---|---|---|
| 001-01.a1.c1 (high rsi trend continuation) | 0.331 | 0.86 | -2.3 | -97.16 | rsi_mom 1.01, 0.86; gate -0.01, 0.7 | None bars of 1d |
| 018-05.b1 (plunge in uptrend rebounds) | 0.324 | 0.88 | -2.3 | -107.82 | plunge 0.16, 0.76; hold 0.83, 0.9; gate 0.01, 1.46 | 72 bars of 1h |
| 092-01.e1.e1.e1 (long run pause continues) | 0.181 | 0.97 | -0.4 | -53.44 | run_len 0.06, 1.08; hold 0.93, 0.97; gate 0.01, 0.82 | 18 bars of 4h |
| 031-01.g1.g1.g2.g1.d1 (thursday rise into weekend) | 0.089 | 0.77 | -1.9 | -25.03 | rise14 0.58, 0.93; hold 0.42, 0.62; gate -0.01, 1.1 | 2 bars of 1d |
| 074-01.b1.d2 (run break fade steep slide) | -0.08 | 2.13 | -3.5 | +31.09 | run_depth 0.59, 2.12; ret20 0.42, 2.15; gate -0.01, 3.07 | 1 bars of 1d |
| 031-01.g1 (weekly gains carry into saturday) | 0.036 | 0.62 | -2.2 | -11.11 | week_ret 1.0, 0.62; gate -0.02, 0.46 | 1 bars of 1d |
| 031-01.g1.g1.g1.g3 (volatile down day next day rebound) | 0.034 | 0.68 | -2.1 | -19.57 | fall 1.02, 0.69; gate -0.02, 1.08 | 1 bars of 1d |
| 030-03.b1.b2.d1 (heavy volume bottom close rebound) | 0.027 | 0.54 | -3.3 | -12.40 | loc_low 1.06, 0.55; gate -0.06, 0.87 | 1 bars of 1d |
| 067-02.b1.b1.d3 (calm choppy month rise continues) | 0.026 | 0.82 | -0.7 | -8.05 | month_move 1.39, 0.94; hold 0.1, 0.8; gate -0.48, 1.29 | 7 bars of 1d |
| 011-01.b2.b2.b1.d3.b1 (turbulent weekend fall rebound) | 0.023 | 0.71 | -1.7 | -8.18 | wkend_fall 0.21, 0.35; hold 0.82, 0.97 | 3 bars of 1d |
| 026-04.b2.d1.d2.d2 (heavy weekend falls continue) | -0.016 | 0.96 | 0.1 | +2.84 | weekend_fall 0.95, 0.94; hold 0.05, 4.46 | 12 bars of 1h |
| 077-01.b1 (choppy agitated width graded rebound) | 0.013 | 0.41 | -2.3 | -3.76 | width_vs_swing 1.0, 0.41 | 1 bars of 1d |
| 032-01.b1.b1.e2.d1.d1.d2 (calm chop continuation lean) | 0.01 | 0.16 | -2.2 | +5.12 | scaled_move 1.83, 0.8; hold -0.92, -0.22; gate 0.08, 2.55 | 7 bars of 1d |
| 026-03.d3.d1.d1 (saturday continuation with weekly trend) | 0.009 | 0.53 | -1.3 | +0.39 | sat 0.27, 0.57; week 0.18, 0.45; hold 0.45, 0.41; gate 0.09, -0.42 | 48 bars of 1h |
| 011-01.b2.b1.d1 (weekend reversal in rising volatility) | -0.006 | 13.5 | -0.5 | +2.90 | weekend_move 1.86, -4.88; hold -0.71, -1.81 | 2 bars of 1d |

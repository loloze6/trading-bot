# Why, /home/user/trading-bot/trading-bot/portfolios/v8_24coins/portfolio.json (explore half, 2174 days, 19 coins)

## The chain

1. **Why does the portfolio lose money?** Because **it is long when the market falls hard or falls, mostly on coins moving on their own, coins in rising agitated markets and more volatile coins**.
   Counts: the side loses 334.2 points on those 668 days (the same in the falls that set the size: side -73.0); on its 974 losing days it loses 467.5 points: side -409.1, coins chosen -46.3, costs and within-day -12.1; in the falls that set the size, 67.0 points: side -73.0, coins chosen +8.1, costs and within-day -2.1; on which coins: coins moving on their own carry -204.4 points with 52% of the exposure, losing -1.28 usual moves per unit of risk against the others (t -14.0); coins in rising agitated markets carry -75.8 points with 17% of the exposure, losing -1.54 usual moves per unit of risk against the others (t -10.5); more volatile coins carry -155.1 points with 31% of the exposure, losing -1.16 usual moves per unit of risk against the others (t -9.1); the next levels read coins moving on their own.
2. **Why "it is long when the market falls hard or falls, mostly on coins moving on their own, coins in rising agitated markets and more volatile coins"?** Because **its strategies keep 77% of their long exposure before the market falls hard or falls**.
   Counts: net exposure 0.102 per day before those moves against 0.132 before the opposite moves (t -3.3); by half: 2016-2018 80%; 2019-2021 77%.
3. **Why "its strategies keep 77% of their long exposure before the market falls hard or falls"?** Because **of that exposure, 60% is held by signals, which keep 78% of it, 42% is held by holding periods, which keep 78% of it, -2% by the trade gate, which keeps 98%**.
   Counts: 2016-2018: signals keep 0.83, holding periods keep 0.77; 2019-2021: signals keep 0.73, holding periods keep 0.82; the loss in those moves: points -206.4, signals -115.4, holding periods -90.4, the trade gate +1.4, costs and within-day -2.0.
   Stop: names elements of the config: the signals (components) and the holding periods.

## Level 1: the portfolio by what the market did (points)

| Market | Days | Points | Side held | Coins chosen | Costs, within-day | Net exposure per day |
|---|---|---|---|---|---|---|
| fell hard | 263 | -212.64 | -220.54 | +16.23 | -8.33 | 0.1097 |
| fell | 405 | -91.56 | -113.65 | +19.37 | +2.72 | 0.1278 |
| flat | 627 | +23.96 | +3.26 | +22.79 | -2.09 | 0.1601 |
| rose | 562 | +206.08 | +215.96 | -6.53 | -3.35 | 0.1601 |
| rose hard | 317 | +386.45 | +401.26 | -11.34 | -3.47 | 0.1621 |

## On which coins: the position's points in the costly moves, by coin characteristic (each splits the total)

| Characteristic | Group | Points | Share of the exposure | Loss per unit of risk | t |
|---|---|---|---|---|---|
| its usual swing | more volatile | -155.1 | 0.314 | -1.164 | -9.1 |
| its usual swing | calmer | -143.5 | 0.686 | -0.738 | 9.1 |
| continuation of its moves | trending (moves continue) | -177.0 | 0.515 | -1.144 | -8.5 |
| continuation of its moves | reverting (moves reverse) | -121.5 | 0.485 | -0.746 | 8.5 |
| its traded volume | less traded | -163.4 | 0.537 | -0.842 | 4.4 |
| its traded volume | more traded | -135.2 | 0.463 | -1.045 | -4.4 |
| its time since listing | older | -180.2 | 0.642 | -1.04 | -4.0 |
| its time since listing | younger | -118.4 | 0.358 | -0.852 | 4.0 |
| how closely it follows the market | moving on its own | -204.4 | 0.518 | -1.28 | -14.0 |
| how closely it follows the market | following the market | -94.2 | 0.482 | -0.627 | 14.0 |
| its market type | unknown | -90.4 | 0.272 | -0.915 | 1.3 |
| its market type | rising agitated | -75.8 | 0.166 | -1.538 | -10.5 |
| its market type | rising calm | -67.2 | 0.199 | -1.192 | -4.2 |
| its market type | choppy calm | -39.8 | 0.144 | -0.683 | 4.7 |
| its market type | choppy agitated | -13.6 | 0.04 | -0.696 | 2.3 |
| its market type | falling agitated | -12.3 | 0.035 | -0.786 | 2.2 |
| its market type | falling calm | +0.5 | 0.144 | -0.226 | 13.2 |

Named (tells apart here, in the falls that set the size and in each half): how closely it follows the market: moving on its own (t -14.0), its market type: rising agitated (t -10.5), its usual swing: more volatile (t -9.1)

## Levels 2 and 3: the exposure before the costly moves, by kind

| | Before the costly moves | Before the opposite moves | Kept | t | Share |
|---|---|---|---|---|---|
| total | 0.1019 | 0.1319 | 0.77 | -3.3 | 1.0 |
| signals | 0.0612 | 0.0787 | 0.78 | -2.5 | 0.6 |
| holding periods | 0.0429 | 0.0553 | 0.78 | -2.9 | 0.42 |
| the trade gate | -0.0022 | -0.0022 | 0.98 | 0.0 | -0.02 |

## Every strategy (ordered by its share of the exposure before the costly moves)

| Strategy | Share | Kept | t | Points in the costly moves | Parts (share of its exposure, kept) | Holding period |
|---|---|---|---|---|---|---|
| 001-01.a1.c1 (high rsi trend continuation) | 0.334 | 0.81 | -2.7 | -58.74 | rsi_mom 1.01, 0.81; gate -0.01, 0.74 | None bars of 1d |
| 018-05.b1 (plunge in uptrend rebounds) | 0.281 | 0.85 | -2.3 | -63.79 | plunge 0.19, 0.86; hold 0.81, 0.85; gate 0.01, 1.12 | 72 bars of 1h |
| 092-01.e1.e1.e1 (long run pause continues) | 0.144 | 0.93 | -0.7 | -24.93 | run_len 0.06, 0.95; hold 0.93, 0.94; gate 0.01, 0.71 | 18 bars of 4h |
| 031-01.g1.g1.g2.g1.d1 (thursday rise into weekend) | 0.088 | 0.81 | -1.2 | -16.10 | rise14 0.59, 1.11; hold 0.41, 0.58 | 2 bars of 1d |
| 031-01.g1.g1.g1.g3 (volatile down day next day rebound) | 0.047 | 0.89 | -0.5 | -15.06 | fall 1.02, 0.9; gate -0.02, 1.31 | 1 bars of 1d |
| 032-01.b1.b1.e2.d1.d1.d2 (calm chop continuation lean) | 0.044 | 0.46 | -2.0 | -3.68 | scaled_move 1.11, 0.99; hold -0.11, -0.11 | 7 bars of 1d |
| 031-01.g1 (weekly gains carry into saturday) | 0.031 | 0.57 | -2.2 | -6.60 | week_ret 1.03, 0.57 | 1 bars of 1d |
| 030-03.b1.b2.d1 (heavy volume bottom close rebound) | 0.029 | 0.72 | -1.4 | -8.59 | loc_low 1.03, 0.72; gate -0.03, 0.72 | 1 bars of 1d |
| 011-01.b2.b2.b1.d3.b1 (turbulent weekend fall rebound) | 0.027 | 0.84 | -0.7 | -5.43 | wkend_fall 0.29, 0.55; hold 0.71, 1.02 | 3 bars of 1d |
| 074-01.b1.d2 (run break fade steep slide) | -0.026 | 1.5 | -1.1 | +4.51 | run_depth 0.62, 1.53; ret20 0.38, 1.46 | 1 bars of 1d |
| 067-02.b1.b1.d3 (calm choppy month rise continues) | 0.024 | 0.81 | -0.6 | -5.53 | month_move 1.83, 1.06; hold 0.12, 0.81; gate -0.96, 1.46 | 7 bars of 1d |
| 077-01.b1 (choppy agitated width graded rebound) | 0.018 | 0.42 | -1.8 | -2.55 | width_vs_swing 1.0, 0.42 | 1 bars of 1d |
| 026-04.b2.d1.d2.d2 (heavy weekend falls continue) | -0.017 | 1.95 | -1.2 | +2.66 | weekend_fall 1.0, 1.9; hold 0.06, 4.89 | 12 bars of 1h |
| 026-03.d3.d1.d1 (saturday continuation with weekly trend) | 0.015 | 1.01 | 0.0 | -0.84 | sat 0.27, 0.9; week 0.2, 0.44; hold 0.53, 0.83; gate 0.07, -0.12 | 48 bars of 1h |
| 011-01.b2.b1.d1 (weekend reversal in rising volatility) | 0.009 | 22.97 | 0.7 | -1.73 | weekend_move 0.44, 5.97; hold 0.67, -43.18 | 2 bars of 1d |

# Why, /home/user/trading-bot/trading-bot/portfolios/v8_24coins/portfolio.json (explore half, 2174 days, 19 coins)

## The chain

1. *loss source, on which coins* **Why does the portfolio lose money?** Because **it is long when the market falls hard or falls, mostly on coins moving on their own, coins in rising agitated markets and more volatile coins**.
   Counts: the side loses 334.2 points on those 668 days (the same in the falls that set the size: side -73.0); on its 974 losing days it loses 467.5 points: side -409.1, coins chosen -46.3, costs and within-day -12.1; in the falls that set the size, 67.0 points: side -73.0, coins chosen +8.1, costs and within-day -2.1; on which coins: coins moving on their own carry -204.4 points with 52% of the exposure, losing -1.28 usual moves per unit of risk against the others (t -14.0); coins in rising agitated markets carry -75.8 points with 17% of the exposure, losing -1.54 usual moves per unit of risk against the others (t -10.5); more volatile coins carry -155.1 points with 31% of the exposure, losing -1.16 usual moves per unit of risk against the others (t -9.1); the next levels read coins moving on their own.
2. *how it arises* **Why "it is long when the market falls hard or falls, mostly on coins moving on their own, coins in rising agitated markets and more volatile coins"?** Because **its strategies keep 77% of their long exposure before the market falls hard or falls**.
   Counts: net exposure 0.102 per day before those moves against 0.132 before the opposite moves (t -3.3); by half: 2016-2018 80%; 2019-2021 77%.
3. *decision part* **Why "its strategies keep 77% of their long exposure before the market falls hard or falls"?** Because **of that exposure, 60% is held by signals, which keep 78% of it, 42% is held by holding periods, which keep 78% of it, -2% by the trade gate, which keeps 98%**.
   Counts: 2016-2018: signals keep 0.83, holding periods keep 0.77; 2019-2021: signals keep 0.73, holding periods keep 0.82; the loss in the worst falls on coins moving on their own: signals -35.2, holding periods -14.8, the trade gate +0.3.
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

## The loss in the worst falls, by strategy (points; the one per-strategy view, 2026-12-16)

| Strategy | Points |
|---|---|
| 018-05.b1 | -17.0 |
| 001-01.a1.c1 | -13.8 |
| 031-01.g1.g1.g2.g1.d1 | -8.8 |
| 092-01.e1.e1.e1 | -7.4 |
| 032-01.b1.b1.e2.d1.d1.d2 | -7.3 |
| 031-01.g1.g1.g1.g3 | -5.1 |
| 031-01.g1 | -4.3 |
| 067-02.b1.b1.d3 | -4.3 |
| 077-01.b1 | -2.2 |
| 030-03.b1.b2.d1 | -2.0 |
| 074-01.b1.d2 | -0.7 |
| 011-01.b2.b1.d1 | -0.6 |
| 011-01.b2.b2.b1.d3.b1 | -0.2 |
| 026-03.d3.d1.d1 | +0.2 |
| 026-04.b2.d1.d2.d2 | +0.5 |

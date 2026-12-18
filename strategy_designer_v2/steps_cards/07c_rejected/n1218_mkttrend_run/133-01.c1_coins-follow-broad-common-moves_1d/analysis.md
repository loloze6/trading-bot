---
line: 7.c no effect
backtest: 133-01.c1_coins-follow-broad-common-moves_1d
idea tested: 133-01.c1_coins-follow-broad-common-moves
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 1
cost: 2.6255 USD
---
## Findings
- **F1:** The test's forecast ranks moves by a squared size, but the plain signed excess return after common moves is positive at almost every horizon and size; it is mostly too weak to tell from 0 (5 days: small up +1.78 % t 1.08, mid up +0.75 % t 0.66, big up +3.06 % t 1.47). This matches the plan's slope t of -0.47 on 6021 cases: the effect is not graded the way the forecast assumed.
- **F2:** The one clear effect is after the largest third of common 3-day rises: over the next 3 days the coin's excess return in the rise's direction is +2.79 % (t 2.77, 579 cases). It weakens at 5 days (+3.06 %, t 1.47) and 10 days (+5.69 %, t 1.72), and over 1 day it is +0.21 % (t 0.72).
- **F3:** The largest common 3-day falls are not followed. Over the next 3 days the excess move in the fall's direction is +0.42 % (t 0.38, 435 cases); at 5 days it is -0.13 % (t -0.07); at 1 day it is -0.61 % (t -1.27). The effect lives on the long side only.
- **F4:** After a large common move (more than one usual 3-day swing), a coin whose own 3-day move lagged the other coins moves the market's way. Its excess return is +1.55 % over 3 days (t 2.62, 598 cases) and +1.93 % over 5 days (t 1.78, 356 cases).
- **F5:** That laggard does not close its gap with the other coins. Its return relative to the other coins, in the gap-closing direction, is +0.18 % over 3 days (t 0.54), +0.40 % over 5 days (t 0.92) and -0.65 % over 10 days (t -0.93). It follows the market with it, not ahead of it, so the brief's catch-up claim is not in the data.
- **F6:** At 5 days the positive excess return is spread across coins. It is clearest on XMR (+1.74 %, t 2.28, 263 cases), ZEC (+1.71 %, t 2.06, 263 cases) and BTC (+0.92 %, t 1.87, 338 cases). ALGO is the only coin below 0 (-0.88 %, t -0.68).
- **F7:** The cost of a trade is 0.32 %, against a measured unusual move of -0.00 % per case at 5 days. The +2.79 % three-day excess return after large common rises (F2) is about 9 times that cost.

## Ideas
- `133-01.c1.c1_broad-rises-carry-on` (from F2, F3, F7, F1): When the run's coins have risen together over the last 3 days, a coin keeps rising over the next 3 days, and the rise is larger the bigger the coins' average 3-day rise is against its usual 3-day swing.
- `133-01.c1.c2_laggards-follow-broad-moves` (from F4, F5, F6): When the run's coins have moved together over the last 3 days and a coin's own 3-day move lagged the other coins', the coin moves the same way as the common move over the next 3 days, more so the bigger the common move is against its usual 3-day swing.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

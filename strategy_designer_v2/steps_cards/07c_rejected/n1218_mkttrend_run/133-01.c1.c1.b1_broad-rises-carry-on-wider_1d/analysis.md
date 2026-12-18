---
line: 7.c no effect
backtest: 133-01.c1.c1.b1_broad-rises-carry-on-wider_1d
idea tested: 133-01.c1.c1.b1_broad-rises-carry-on-wider
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6197 USD
---
## Findings
- **F1:** On the 3-day grid, the coins' standardised 3-day market move carries a coin's excess return only in its top fifth (mean standardised move 1.97): there the excess is +2.43 % (t 2.51, 605 cases, 135 days) against the coin's usual 3-day swing of 12.6 %. In the other four fifths it is -0.53 %, -1.22 %, -0.31 % and -0.34 % (all |t| < 1.6). The tested regime (every bar with any broad rise) is mostly made of these empty cases, which is why its mean is +0.13 % (t 0.41, 577 days) and its size is -0.09 % (t -0.32).
- **F2:** Inside that top fifth, the 3-day carry-on lives in a rising trend: +3.96 % (t 2.65, 307 cases). In a falling trend it is +1.26 % (t 0.95, 137 cases) and in a choppy trend +0.02 % (t 0.02, 138 cases). Agitated markets give +3.88 % (t 1.93, 199 cases) against -0.24 % (t -0.35, 191 cases) for calm ones.
- **F3:** The effect is uneven across periods. In the top fifth, 2017 gives +6.52 % (t 3.68, 114 cases) and 2019 gives +2.71 % (t 1.38), while 2016, 2018 and 2020 give -0.34 %, +0.01 % and -0.36 %. It is also not graded inside the top fifth: the lower half earns +3.87 % (t 2.60) and the upper half +0.94 % (t 0.79). Over all rises the Spearman correlation of the standardised market move with the coin's excess return is only 0.083.
- **F4:** Taken on both sides, the market's 3-day move signed by its direction predicts the coin's excess return more clearly at 5 days than at 3. At 5 days it is +1.46 % (t 2.34, 2188 cases, 452 days), at 3 days +0.72 % (t 1.99, 770 days) and at 1 day +0.10 % (t 0.77). On the fall side, after mild 3-day market falls the coin's 5-day excess is -2.23 % (t -2.06, 358 cases).
- **F5:** The brief's own mechanism, laggards catching up, is absent. A coin's 3-day gap to the market, signed, predicts its next 3-day return against the market by +0.08 % (t 0.40, 3722 cases). In broad moves (breadth above one half) with the largest gaps it is -0.21 % (t -0.35, 651 cases). The coin moves with the market, not toward it.

## Ideas
- `133-01.c1.c1.b1.c1_broad-rises-carry-rising-market` (from F1, F2, F3): In a rising market, when the run's coins have risen together over the last 3 days, a coin keeps rising over the next 3 days, and the rise is larger the bigger the coins' average 3-day rise is against its usual 3-day swing.
- `133-01.c1.c1.b1.c2_broad-moves-carry-five-days` (from F4, F1, F5): When the run's coins have moved together over the last 3 days, a coin moves the same way over the next 5 days, and the move is larger the bigger the coins' average 3-day move is against its usual 3-day swing.
- `133-01.c1.c1.b1.c3_broad-rises-carry-agitated` (from F1, F2): In an agitated market, when the run's coins have risen together over the last 3 days, a coin keeps rising over the next 3 days, and the rise is larger the bigger the coins' average 3-day rise is against its usual 3-day swing.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 133-04.b1.b1_down-volume-share-more-coins_1d
idea tested: 133-04.b1.b1_down-volume-share-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4946 USD
---
## Findings
- **F1:** Over 3 days the down-day volume share does point the brief's way, but too weakly to separate from chance: in rising calm on a 3-day grid, the short-side excess rises from -1.86 % (t -1.47, 64 cases) in the lowest share quintile to +1.04 % (t 1.26) in the highest; Spearman is 0.145 (p 0.010), but the day-summed t is only 1.95 over 185 days, and 0.62 in w1–w12 against 1.97 in w13–w18.
- **F2:** At the tested 10-day horizon the slope does not hold across the halves: the day t is 1.39 over all 93 cases (53 days), -0.60 in w1–w12 (30 cases) and 1.91 in w13–w18 (63 cases); the low-share quintile's -10.4 % (t -1.88, 19 cases) carries most of it. This matches step 5's t of -0.43.
- **F3:** Higher 20-day volatility inside rising calm comes before larger falls over 3 days: Spearman 0.163 (p 0.006), day t 2.09 over 278 cases on 165 days. It is not held per coin (BTC day t 1.08, XMR 1.70, ADA -0.02), and over 5 days the day t is 0.19 and the lowest within-coin volatility quintile shows -2.83 % (day t -2.00, 35 cases).
- **F4:** The one-day return z-score flips sign with the horizon, so it is no stable signal: over 3 days the short-side slope has day t +2.20 (278 cases), and over 5 days it has day t -1.81 (171 cases).
- **F5:** By weekday, short-side next-day excess returns are negative on Fridays in both halves (-0.80 %, day t -1.44, w1–w12; -1.34 %, day t -2.03, w13–w18) and positive on Mondays (+1.31 %, t 1.60; +1.07 %, t 1.22); with 7 weekdays × 2 halves, no single cell passes |t| 2.6.
- **F6:** The book loses through the trades, and the losses are not concentrated in weak signals: net trade returns average -10.0 % on BTC (138 trades), -45.0 % on ATOM (11) and -12.4 % on ZEC (25). By entry-forecast quartile they are -5.5 %, -4.8 %, -16.2 % and -10.2 %, with no gradient favouring stronger shorts.
- **F7:** The size cannot pay for the trades: the total move per case is -2.27 % against the 0.30 % a trade costs (-7.6 times), and the unusual move is -0.90 % (t -0.77, 206 days). The short works against the coin's rise and against the idea's own effect.

## Ideas
- No ideas: Across about 15 features, 5 horizons and two halves of the windows, no pattern in rising calm for shorts reaches a day t near 3 or holds the same sign in both halves and per coin. The strongest are the 3-day down-volume share (F1) and the 3-day volatility pattern (F3), both at t about 2, and that is what chance gives among this many looks.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

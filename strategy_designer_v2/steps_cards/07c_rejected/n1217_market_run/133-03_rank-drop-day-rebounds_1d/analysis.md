---
line: 7.c no effect
backtest: 133-03_rank-drop-day-rebounds_1d
idea tested: 133-03_rank-drop-day-rebounds
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3958 USD
---
## Findings
- **F1:** The tested situation shows no rebound over three days: coins in the bottom fifth of the market's places that day trail their own normal drift by -0.52 % (t -0.97), and coins in the 0.25 to 0.4 band below the middle trail it by -0.70 % (t -1.24). The plan's own test gave -0.10 % per case (t -0.58, 7546 cases), against a trade cost of 0.34 %.
- **F2:** What the market did instead after the largest one-day drops in place (more than half the market's places lost) was continue falling. The coin trailed its drift by -1.26 % over the next 3 days (t -2.35) and by -0.32 % over the next day (t -1.65). Smaller drops of 0.25 to 0.5 of the places show +0.17 % (t 0.25), so the continuation sits in the largest drops.
- **F3:** The jump up in place is the side that is given back, and only over a longer horizon. After a one-day rise of more than half the market's places, the coin trailed its drift by -5.21 % over the next 10 days (t -2.09); over 3 days the same cases show +0.23 % (t 0.23).
- **F4:** The giving-back of a top place lives in the choppy trend. A coin in the top quarter of the market's places, in a choppy market, trailed its drift by -4.02 % over the next 10 days (t -2.13). In a falling market the same reading is -4.03 % (t -1.61), in a calm market -3.15 % (t -1.42), and in a rising market +4.55 % (t 0.86).
- **F5:** The coin's own one-day move, scaled by its 30-day volatility, gives back only a little the next day (slope t -2.06). Its place among the coins carries forward the same day (slope +0.006, t 1.92). Neither shows over 3 days (place t -0.11, own move t 1.16), so the shared and the unshared parts of the move do not separate at the plan's horizon.
- **F6:** The tested long fails in every year and on every coin. Over 3 days after a place below the middle, 2018 shows -2.42 % (t -2.19) and no year reaches t 1. LTC, the coin with the most cases, shows -0.82 % (t -1.49, 315 cases), and no coin reaches t 1.

## Ideas
- `133-03.c1_rank-jump-up-gives-back` (from F3, F4): When a coin's place among the market's 25 large coins jumps up in one day, the coin falls over the next ten days, and the more places it gained that day, the larger the fall.
- `133-03.c2_choppy-top-place-fades` (from F4, F3): In a choppy market, when a coin's place among the market's 25 large coins rises toward the top in one day, the coin falls over the next ten days, and the higher its place that day, the larger the fall.
- `133-03.c3_rank-collapse-keeps-falling` (from F2, F1, F6): When a coin's place among the market's 25 large coins drops in one day, the coin keeps falling over the next three days, and the more places it lost that day, the larger the further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

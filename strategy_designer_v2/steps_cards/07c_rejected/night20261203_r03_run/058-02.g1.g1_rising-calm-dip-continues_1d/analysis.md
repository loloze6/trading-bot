---
line: 7.c no effect
backtest: 058-02.g1.g1_rising-calm-dip-continues_1d
idea tested: 058-02.g1.g1_rising-calm-dip-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4255 USD
---
## Findings
- **F1:** Inside rising calm, 5-day dips do not continue over the plan's 5 days. On the test's own grid, the short's gain against holding is -0.036 % with a t of -0.05 over 206 days. The unusual move is -0.13 % per case, with a t of -0.24 over 362 days. That is 0.004 of the coin's usual 5-day move of 11.09 %, so the effect is nil.
- **F2:** Over 1 to 2 days the market does the opposite of the idea: dips bounce. Against the coin's mean, the deepest 5-day-dip quintile gains +0.57 % next day (t 1.31, 111 days) and the second gains +0.45 % (t 1.40, 128 days). The deepest quartile gains +0.98 % over 2 days (t 1.36, 68 days). Bars at the 5-day high give -0.01 % to -0.28 %.
- **F3:** At 5 days the deepest dips show no stable direction. The deepest quintile is -2.64 % on the plan's grid (t -1.43, 22 days), but the deepest quartile's 5-day excess return swings from -1.59 % (t -0.88) to +3.49 % (t 1.74) across the five grid offsets. By coin it runs from +8.63 % (ZEC) and +3.82 % (ADA) to -0.28 % (BTC), -0.39 % (ETH) and -1.49 % (XMR).
- **F4:** Over 10 days the deeper dips do fall further, more so when the dip is measured from the 20-day high:
- **F5:** Closes far below the 20-day mean point the same way over 10 days. The lowest quartile (-1.7 swings) is -2.88 % on all bars and -3.16 % on the grid (t -0.90, 16 days), against +4.58 % for the highest quartile. At 5 days, closes below the 50-day mean give -1.34 % (t -1.22, 27 days).
- **F6:** The coin's drift works against any short here. The coins' mean 5-day return is +1.1 % to +1.7 % (BTC +1.49 %, ETH +1.12 %, ZEC +1.67 %), and bars at the 5-day high gain +2.69 % in excess over 5 days (t 1.33, 33 days). So the book's total move per case is -0.86 %, which is -2.9 times the 0.30 % cost of a trade. Only a slower, deeper weakness of about 3 % to 5 % over 10 days (F4) would cover both the drift and the cost.

## Ideas
- `058-02.g1.g1.c1_deep-20-day-slide-continues` (from F4, F5, F6, F1): In a rising, calm market, the further a coin's close sits below its highest close of the past 20 days, measured against its usual daily swing over the past 30 days, the larger its fall over the next 10 days.
- `058-02.g1.g1.c2_rising-calm-dip-continues-10-days` (from F4, F2, F3): In a rising, calm market, the further a coin's close sits below its highest close of the past 5 days, measured against its usual daily swing over the past 30 days, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

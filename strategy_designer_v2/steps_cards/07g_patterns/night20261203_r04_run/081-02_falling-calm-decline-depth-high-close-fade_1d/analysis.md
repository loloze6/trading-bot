---
line: 7.g patterns
backtest: 081-02_falling-calm-decline-depth-high-close-fade_1d
idea tested: 081-02_falling-calm-decline-depth-high-close-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3574 USD
---
## Findings
- **F1:** Across all 928 falling-calm coin-days, the next day's return in the short direction, after removing each coin's own drift, is +0.20 % (t 1.49). Sorting those days by where the close sits in the day's range shows no graded pattern. By close-location quintile, from lowest to highest close, the means are -0.13 %, -0.01 %, +0.56 %, +0.12 % and +0.48 %, with t from -0.40 to 1.95. The top two quintiles are not the strongest in order, so the brief's "nearer the high, larger fall" does not appear.
- **F2:** Depth of the 60-day decline does not grade the next-day fall in falling calm markets. By 60-day-return quintile, from deepest to shallowest, the means are +0.05 %, +0.46 %, +0.49 %, +0.58 % and +0.14 %, with t from 0.09 to 1.45. The deepest declines are the weakest, which matches the tested book's -0.35 Sharpe and the size of +0.01 % against a 0.32 % trade cost.
- **F3:** The strongest single cell is the 3-day short-direction move after a 20-day return between -18 % and -10% (second quintile): +3.21 % (t 3.73, 52 non-overlapping cases). It is not graded. The deepest 20-day quintile gives +0.42 % (t 0.34), and the shallower ones +0.23 % to +0.66 %. Distance from the 20-day high repeats the same shape: +2.81 % in its second quintile (t 3.21, 52 cases) against +0.48 % in its deepest.
- **F4:** After the sharpest 5-day falls (lowest quintile, -26 % to -6 %), the coin keeps falling. The short-direction move is +0.93 % over the next day (t 2.48, 180 cases) and +2.51 % over 3 days (t 2.30, 59 cases). The other quintiles do not grade it: the next-day means are -0.02 %, +0.35 %, -0.26 % and +0.19 %. This continuation of a sharp leg in a falling calm market is already held on the regime map, as 074-01.b1.d1.d1 "run break fade after sharp leg" and 070-01.b1.b1 "calm decline depth fade".
- **F5:** The results are unstable across windows and coins. By window, the next-day means run from -1.18 % (w13, 104 days) to +0.81 % (w9, 220 days). By coin, they run from -1.06 % (ADA, 21 days) to +0.43 % (LTC, 439 days). No weekday stands out beyond chance either: the largest is Sunday at t 2.06 out of 7.
- **F6:** About 16 tables of 5 cells each were read, roughly 80 cells. The largest t among them is 3.73 (F3), and it is non-monotonic with only 52 cases. At that number of looks, it cannot be told apart from chance.

## Ideas
- No ideas: In falling calm markets, neither the close's place in the day's range nor the depth of the decline grades the next days' fall (F1, F2). The only cells that stand out are isolated and non-monotonic, or repeat strategies already held in falling calm short (F3, F4, F6). They were found among about 80 cells read by close location, 1-, 5-, 20- and 60-day returns, volatility, relative range, body, volume, distance from the 20-day high, weekday, window and coin.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.b inconclusive
backtest: 133-02.b1_down-volume-skew-more-coins_1d
idea tested: 133-02.b1_down-volume-skew-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3724 USD
---
## Findings
- **F1:** Step 5's main measure points the way the idea predicts but stays short of the bar: mean of forecast/10 × 3-bar excess return +0.0042, t 1.31 (504 cases, 313 days); size +0.52 % per case, t 1.76 (345 days). The test already used all 19 coins and folds A to D, so no more data is available to sharpen it.
- **F2:** On the explore half, a short in rising calm bars with heavier down-day volume (raw 10-day log skew above 0, 3-day grid) earned nothing after drift: mean short gain −0.17 %, t −0.31 (181 cases, 122 days).
- **F3:** The gradient is not steady. By skew quintile the 3-day short gain is −0.05 %, −1.43 %, −0.45 %, −1.08 % and +1.21 % (t −0.04, −1.09, −0.71, −1.26, +1.41; about 67 cases each). Spearman between skew and short gain is 0.083 (p 0.13), so only the heaviest fifth leans the idea's way, and not clearly.
- **F4:** Other horizons do not show it either. Short gain on skew-above-0 cases is +0.08 % at 1 day (t 0.37, 572 cases), −0.12 % at 5 days (t −0.13, 113 cases) and +0.76 % at 10 days (t 0.34, 57 cases).
- **F5:** The effect is mixed across windows and coins rather than living in one part:
- **F6:** Splitting by the prior 10-day return gives no clear pocket either. Lowest tercile (−11.3 %) +1.18 % (t 1.07), middle −1.24 % (t −1.47), highest (+13.8 %) −0.09 % (t −0.09), each about 54 cases.
- **F7:** The total move per case (+0.09 %) is 0.3 times the 0.30 % cost of a trade, and the book lost: Sharpe −0.44, yearly return −20.4 %. The drift of a rising calm coin (−0.43 % in the short's direction over 3 days) eats the small unusual move.

## Ideas
- No ideas: The test already used all the data available (F1), and the explore half shows no part of it where the effect is clearly present: no skew quintile, horizon, prior-return tercile or sizable coin reaches t 2 with enough cases (F2 to F6). On this data the theme's effect is not in the data beyond a weak, uncertain lean.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.c no effect
backtest: 081-02_falling-calm-decline-depth-high-close-fade_1d
idea tested: 081-02_falling-calm-decline-depth-high-close-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6473 USD
---
## Findings
- **F1:** In the explore half, falling-calm days with a close in the upper half of the range fell more than the coin's drift on the 10-day-decline tercile with the deepest drop (mean 10-day return -11.9%). The short-direction excess was +0.82% over 1 day (t 1.80, n 146) and +1.45% over 2 days (t 2.28, n 74), against -0.07% and +0.40% in the middle tercile.
- **F2:** The test's grading variable, the 60-day return, does not order the next-day move of high-close days (Spearman rho 0.061, p 0.23, n 396; 40-day rho 0.012, p 0.83). The 10-day return does (rho 0.099, p 0.048). The decline that matters is the last one to two weeks, not the few months the plan graded by, and the plan also standardised it against its own last 60 values.
- **F3:** The 5-day decline gives the same picture. On the deepest tercile of high-close days (mean 5-day return -6.5%), the short excess was +0.79% over 1 day (t 1.86, n 152) and +1.33% over 2 days (t 2.05, n 75). The tercile with the strongest 5-day rise gave +0.21% and +0.62%.
- **F4:** The effect is specific to calm markets, as the brief says. High-close days in falling agitated markets gave a short excess of -0.07% (t -0.18, n 229), and +0.02% on their deepest 20-day-decline tercile (n 76).
- **F5:** The deep-10-day, high-close short is positive in every window group: w1-6 +0.65% (n 5), w7-10 +0.96% (n 83), w11-14 +0.70% (n 42), w15-18 +0.49% (n 16). It is also positive on BTC (+1.17%, n 42), LTC (+0.92%, n 76) and XMR (+0.61%, n 18). It is negative only on ADA and XRP, with 5 cases each. By year it is weaker, turning negative in 2021 (-1.39%, n 20, on the 20-day split).
- **F6:** Close location alone ranks the next day in falling calm: Spearman rho 0.092 (p 0.005) between close location and the short-direction next day. The top close-location quintile shows -0.48% long excess (t -1.74) against +0.13% in the bottom quintile. The same negative slope shows in choppy agitated (rho -0.133) and falling agitated (rho -0.112), so it is not a calm-market feature by itself.
- **F7:** The size is too small to pay for a one-day trade but large enough for a two-day one. The tested 1-day idea had an unusual move of +0.01% (t 0.05) against a 0.32% trade cost. The deep-decline high-close case gives about +1.4% short excess over 2 days in the explore half, about 4 times the cost.

## Ideas
- `081-02.c1_calm-downtrend-10-day-fade` (from F1, F2, F4, F5, F7): In a falling, calm market, a day that closes in the upper half of its own range is followed by a fall over the next two days, and the fall is larger the lower the coin's 10-day return.
- `081-02.c2_calm-downtrend-5-day-fade` (from F3, F4, F7): In a falling, calm market, a day that closes in the upper half of its own range is followed by a fall over the next two days, and the fall is larger the lower the coin's 5-day return.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

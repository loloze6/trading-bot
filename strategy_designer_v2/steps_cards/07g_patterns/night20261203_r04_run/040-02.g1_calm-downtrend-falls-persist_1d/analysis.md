---
line: 7.g patterns
backtest: 040-02.g1_calm-downtrend-falls-persist_1d
idea tested: 040-02.g1_calm-downtrend-falls-persist
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3633 USD
---
## Findings
- **F1:** In falling calm markets the short's 3-day excess return is not steady across periods: over 306 non-overlapping cases its mean is +0.62 %, but it is +0.3 % to +2.5 % in w3, w8, w9 and w12 (222 cases) and −1.6 % to −3.5 % in w10, w13, w14 and w18 (84 cases). The book follows the same split, with a mean daily return of +28.8 bps in w9 and +4.6 bps in w8 against −5.5 bps in w12 and −7.1 bps in w13.
- **F2:** The scaled size of the past fall does not grade what follows in falling calm markets. On quintiles of the 1-, 3-, 10-, 20- and 60-day return scaled by the 20-day daily swing (177 to 281 cases), the top-minus-bottom Welch t stays between −1.02 and +0.87, and every Spearman rho is within ±0.08. For the 3-day scaled fall the rho is −0.077.
- **F3:** The strongest of the 13 angles tested is the count of up days in the last 5. The fewest-up-days quintile is followed by a +2.37 % excess short return (day-clustered t 2.20), against −0.73 % for the most-up-days quintile (Welch t −2.47, rho −0.11, 294 cases). Among 13 angles, a t of 2.47 is below what a family-wise bar of about 2.9 would require, so it cannot be told from the best of many chance draws.
- **F4:** The other angles show nothing beyond noise:
- **F5:** The weekday means of the excess short return range from −2.4 % (Saturday) to +2.6 % (Wednesday), with only 39 to 48 cases each. That spread is consistent with chance at a 3-day standard deviation of about 8 %.

## Ideas
- No ideas: In falling calm markets, neither the scaled fall (F2) nor any of the 12 other angles grades what follows (F4, F5). The best candidate, the count of down days (F3), reaches a Welch t of 2.47 among 13 angles, under a multiple-testing bar near 2.9, and the book's gain sits in two windows (F1), so no pattern stands out enough to support an idea.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.c no effect
backtest: 133-06_rise-under-low-funding-squeezes_1d
idea tested: 133-06_rise-under-low-funding-squeezes
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5307 USD
---
## Findings
- **F1:** The tested situation shows no rise. In the backtest's cases, the 3-day unusual move after a rise day with funding under its 90-day average is -0.46 % (t -1.65, 2979 cases, 1062 days). On the explore windows' 3-day grid, the bars with a positive forecast move +0.09 % (t 0.11, 380 cases, 88 days), and rise days with funding below its average move +0.44 % (t 0.88, 340 cases).
- **F2:** The rise-day filter removes the stronger half of the effect. Among bars with funding far below its 90-day average (the top fifth of the gap in its own standard deviations), the 3-day unusual move is +2.92 % after a down day (t 1.51, 97 cases, 39 days) against +0.99 % after an up day (t 0.71, 113 cases, 43 days).
- **F3:** The mirror case of the brief leans the right way but is not certain. Across all bars, the 3-day unusual move is +1.88 % in the top fifth of the funding gap (clustered t 1.47, 210 cases, 61 days), and +1.96 % with the raw basis-point gap (t 2.41, 210 cases). Inside funding below average it rises with the gap's size: lowest third -0.62 %, middle +0.93 %, top +1.74 % (t 1.36, 213 cases, 63 days).
- **F4:** The far-below case points up on 9 of 10 coins, for example XMR +2.77 % (t 2.18, 18 cases) and XRP +2.60 % (40 cases); BCH is the exception at -1.30 %. It is stronger in agitated markets (+2.65 %, t 1.29, 98 cases) than in calm ones (+0.88 %, 52 cases).
- **F5:** The tested situation (a rise day with funding below its average) holds only in falling markets. There the 3-day unusual move is +1.79 % (t 2.19, 85 cases), against +0.15 % in choppy markets (114 cases) and -0.14 % in rising ones (141 cases).
- **F6:** High funding does not unwind; it persists, against the brief's main claim. With funding far above its usual level (bottom fifth of the gap) after a rise day, the 5-day unusual move is +8.71 % (clustered t 2.69, 54 cases, 24 days) and the 10-day move +13.1 % (t 1.71, 28 cases). The same funding after a down day gives -1.84 % over 5 days.
- **F7:** The theme's own claim, a falling move after funding far above usual, is not in the data. Across all bars that fifth moves +0.71 % over 3 days (t 0.41) and +2.65 % over 5 days (t 1.00). The rank correlation of the gap with the next moves is about zero: rho 0.02 at 3 days and -0.07 at 5 days.
- **F8:** The tested idea's total move, -0.14 % per case, is -0.4 times the 0.33 % cost of a trade. A book could only pay from a move like F2's or F6's, which is 3 to 25 times that cost if it is real.

## Ideas
- `133-06.c1_deep-low-funding-rebounds` (from F2, F3, F4, F8): When a coin's funding sits far below its own 90-day average, measured in the gap's own 90-day standard deviations, the coin rises over the next 3 days more than it usually does. The larger the gap, the larger the rise, and the rise is largest after a day on which the coin fell.
- `133-06.c2_squeeze-rise-in-falling-markets` (from F1, F5): When a coin has risen over the last day while its funding sits below its own 90-day average, the coin rises further over the next 3 days, more so the larger the funding gap, only in a falling market.
- `133-06.c3_high-funding-rally-persists` (from F6, F7, F8): When a coin has risen over the last day while its funding sits far above its own 90-day average, the coin keeps rising over the next 5 days. The further funding is above its usual level, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

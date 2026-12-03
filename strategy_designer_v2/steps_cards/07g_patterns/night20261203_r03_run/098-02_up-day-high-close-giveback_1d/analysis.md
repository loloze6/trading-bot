---
line: 7.g patterns
backtest: 098-02_up-day-high-close-giveback_1d
idea tested: 098-02_up-day-high-close-giveback
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4209 USD
---
## Findings
- **F1:** In rising calm markets, the raw place of the close in the day's own range, read on every day and not only up days, grades the next two days. On the 2-day grid (458 cases), the drift-adjusted return falls from +1.32 % in the lowest quintile to +1.19 %, +0.41 %, −0.76 % and −1.09 % in the highest quintile. The raw return of the highest quintile is −0.63 %. The slope is −0.038 per unit of close location (t −3.47), and the Spearman rho is −0.166 (p 0.0003).
- **F2:** The gradient points the same way everywhere I could split it.
- **F3:** The tested idea found no effect (t −0.67, top third −0.12 %), yet the raw close location on up days in the same regime gives t −3.01. The test standardised the close location against its own past 60 bars; the gradient lives in the day's raw place in its range, not in how unusual that place is for the coin.
- **F4:** The effect peaks at two to three days. The close-location slope has t −0.99 over 1 day (924 cases), −3.47 over 2 days (458) and −2.68 over 3 days (304). Over 5 days it is gone: the top-minus-bottom quintile t is +1.01 (181 cases).
- **F5:** The brief's claim that the rise's size compounds with the close is not in the bars.
- **F6:** Relative volume (the day's volume against its 20-day mean) runs the other way, but the evidence is weak.
- **F7:** A short-only book fights the regime's drift. The 2-day raw return in rising calm averages +0.62 % (+0.21 % after the coin's drift, 458 cases). The tested book loses −21.6 bps a day in a position (Sharpe −1.42).

## Ideas
- `098-02.g1_calm-uptrend-high-close-fade` (from F1, F2, F3, F4, F7): In a rising, calm market, the nearer a day's close sits to the top of that day's own high-low range, whether the day rose or fell, the larger the coin's fall over the next two days.
- `098-02.g2_light-volume-high-close-fade` (from F1, F6): In a rising, calm market, a day closing near the top of its own range on volume light against its recent days is followed by a larger fall over the next two days. The nearer the high and the lighter the volume, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

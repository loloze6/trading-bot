---
line: 7.b inconclusive
backtest: 133-01.c1.g2.b1.b2.g1_calm-heavy-breakdown-continuation_4h
idea tested: 133-01.c1.g2.b1.b2.g1_calm-heavy-breakdown-continuation
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4244 USD
---
## Findings
- **F1:** In calm bars that close below the prior 24-hour low, the effect depends on the bar's volume against the previous five days. Above the median volume ratio (1.35) the short-signed 3-bar excess return is +0.85 % (t 3.40, 374 cases). Below it the return is −0.40 % (t −1.70, 354 cases): light breaks lean back up and dilute the test's pooled t of 1.15.
- **F2:** The lean grows with volume almost step by step across sextiles of the volume ratio: −0.56 % (t −2.04) at a ratio of 0.38, then −0.15 %, −0.34 %, +0.73 %, +0.48 %, and +1.33 % (t 4.09) at a ratio of 5.4. Weighting each case by its volume ratio alone gives +0.63 % with t 2.85 over 728 cases. The test instead added standardised volume to depth in equal parts.
- **F3:** The test measured the idea at 3 bars (12 hours), but it shows more clearly over 12 bars (2 days). All calm breaks give +1.99 % at 2 days (t 3.22, 203 cases) against +0.29 % at 12 hours (t 1.40, 751 cases). Heavy-volume breaks give +3.32 % at 2 days (t 5.08, 95 cases).
- **F4:** The heavy-volume continuation is on the idea's side in every coin, at +0.44 % to +1.11 %, and t is above 2 for BTC (2.25), LTC (2.47) and ZEC (2.62). By year it is positive everywhere except 2019 (−0.05 %), with 2020 and 2021 at t 2.90 and 2.94. It is therefore not a one-coin or one-period effect.
- **F5:** Depth grades weakly. Only the deepest quartile of closes below the low carries the move (+0.95 %, t 2.41), and the other three quartiles sit between +0.01 % and +0.15 %. So depth contributes much less than volume to "the larger the move".
- **F6:** The effect is specific to calm markets. Across all known regimes, heavy breaks give only +0.31 % at 12 hours (t 1.07) and +1.62 % at 2 days (t 1.89), against t 3.40 and 5.08 in calm.
- **F7:** At the tested size the effect cannot pay. The test's total move per case of +0.06 % is 0.2 times the 0.31 % cost of a trade. Heavy calm breaks over 2 days move +3.3 % per case, about ten times that cost.

## Ideas
- `133-01.c1.g2.b1.b2.g1.b1_calm-heavy-breakdown-two-days` (from F1, F2, F3, F4, F6, F7): In a calm market, when a 4-hour bar closes below the lowest low of the coin's previous 24 hours, the price keeps falling over the next 2 days. The fall is larger the heavier the bar's volume against the coin's bars of the previous five days.
- `133-01.c1.g2.b1.b2.g1.b2_calm-breakdown-more-coins` (from F1, F4): In a calm market, when a 4-hour bar closes below the lowest low of the coin's previous 24 hours, the price keeps falling over the next 12 hours. The fall is larger the heavier the bar's volume against the coin's bars of the previous five days and the further the close sits below that low.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

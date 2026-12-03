---
line: 7.g patterns
backtest: 059-02.b1.b1_falling-calm-declines-more-coins_1d
idea tested: 059-02.b1.b1_falling-calm-declines-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3980 USD
---
## Findings
- **F1:** In falling calm cases on the 5-day grid, the longer the coin had already stayed in the regime, the lower its 5-day return against its normal drift (Spearman −0.23, p 0.002, 181 cases): about +0.2 % after 0–14 days in the regime, −0.2 % after 15–40 days, and −3.2 % after 41+ days, when the raw 5-day return was −1.6 %.
- **F2:** This age effect holds on all five offsets of the 5-day grid (Spearman −0.18 to −0.23, p 0.002 to 0.019) and with any one window left out (−0.17 to −0.28). The 41+ day bucket has an excess return of −3.2 % to −3.6 % on every offset, with t −1.75 to −2.22 on about 31 days each.
- **F3:** The age effect is not equally strong everywhere. It is negative on BTC (−0.15), LTC (−0.20) and XMR (−0.35), but positive on XRP (+0.10, 12 cases). It is negative in windows w12 (−0.28), w13 and w9, and positive in w3, w8 and w14, so it leans on the longest regime periods (w9 up to 105 days, w12 up to 72).
- **F4:** Daily, the book makes its money late in the regime. With 41+ days in falling calm, the next day's coin return averaged −0.35 % and the book gained +0.46 % a coin-day at a mean position of −0.61. In the first 14 days it lost −0.27 % a coin-day while the coin rose +0.46 %.
- **F5:** The tested situation itself, the 14-day depth below the high scaled by the 30-day swing, does not grade the move. The deepest third had −2.3 % against −1.6 % in the shallowest third, and the Spearman of +0.07 (p 0.37) points the wrong way. Neither the 14-day return (+0.07, p 0.38) nor the 5-day return (+0.10, p 0.22) did better.
- **F6:** The one other pattern I looked at did not hold. The last day's swing-scaled return was significant on one grid offset only (Spearman +0.17, p 0.03), and its p was 0.34 to 0.99 on the four other offsets.

## Ideas
- `059-02.b1.b1.g1_aged-calm-decline-continues` (from F1, F2, F4, F5): In a falling, calm market, the longer the coin has already stayed in that falling, calm state, counted in days, the larger its fall over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

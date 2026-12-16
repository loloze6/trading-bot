---
line: 7.g patterns
backtest: 101-02.g1.b1_deep-slip-more-coins_1d
idea tested: 101-02.g1.b1_deep-slip-more-coins
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3906 USD
---
## Findings
- **F1:** In the explore half, the coin's 30-day usual daily move predicts its 10-day excess return in rising calm, and the backtest's slip forecast does not use it. Higher usual moves are followed by worse returns: Spearman rho -0.27 (p 0.015, 84 cases on the grid at offset 0). The rho is negative on all 10 grid offsets (mean -0.33, from 93 to 102 cases each). The highest third averages -1.6 % excess and the lowest third +6.3 % (Welch t -2.62).
- **F2:** The 30-day usual move measured against its 90-day level points the same way, so volatility waking up inside a calm uptrend comes before weaker returns. Rho is -0.23 at offset 0, negative on 10 of 10 offsets, mean -0.23.
- **F3:** The slip itself points the brief's way in the explore half. The deepest third of slips averages -1.6 % excess over 10 days and the third nearest the high +8.7 % (Welch t 2.15, rho 0.25, p 0.024, 84 cases), and rho is positive on 10 of 10 offsets (mean 0.26). The slip in plain percent (slip × usual move) does slightly better: rho mean 0.30, positive on 10 of 10 offsets.
- **F4:** Within rising calm bars (overlapping, so descriptive only), the two signals add up. The mean 10-day excess runs from +10.8 % for slips near the high with low usual moves (128 bars) down to -4.4 % for deep slips with high usual moves (124 bars) and -5.3 % for deep slips with middle usual moves (85 bars).
- **F5:** The book loses because it shorts nearly everywhere in the regime and sizes up where the coin is calmest. It holds a short on 93 % of rising calm days, and every slip tercile loses per day (deep -0.13 %, mid -0.50 %, near -0.20 %). Positions in the lowest third of usual move lose -0.73 % a day, against -0.17 % for the middle third and +0.07 % for the highest. Rising calm cases overall carry a +0.67 % mean excess (t 0.41, 101 cases), so shorting there by default does not pay.

## Ideas
- `101-02.g1.b1.g1_percent-slip-with-swings` (from F1, F3, F4, F5): In a rising, calm market, the further a coin's close has fallen below its highest close of the past 20 days, measured as a percentage of price, and the larger its 30-day usual daily move, the larger its fall over the next 10 days.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `101-02.g1.b1.g2_calm-uptrend-swings-waking` (from F1, F2, F5): In a rising, calm market, the larger a coin's usual daily move over the past 30 days compared with its usual daily move over the past 90 days, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

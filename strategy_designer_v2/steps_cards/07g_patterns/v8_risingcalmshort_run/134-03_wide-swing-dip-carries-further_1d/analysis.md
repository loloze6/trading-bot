---
line: 7.g patterns
backtest: 134-03_wide-swing-dip-carries-further_1d
idea tested: 134-03_wide-swing-dip-carries-further
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4789 USD
---
## Findings
- **F1:** In the explore half's rising calm bars, taken on the 7-day non-overlapping grid (121 cases with a 20-day swing), the level of the 20-day mean absolute daily move grades the short-side 7-day excess over the coin's drift. The low-swing third (mean 1.24 % a day) rose 3.16 % more than its drift (t -2.55, 34 days). The high-swing third (4.02 % a day) fell 3.31 % more than its drift (t 1.68, 26 days). Spearman is 0.26 (p 0.0035); ranked within each coin it is 0.28 (p 0.002).
- **F2:** The swing effect points the same way inside every coin that has cases on both sides of the median. High-swing minus low-swing short excess is +4.4 points in BTC (54 cases), +8.9 in XMR (20), +28.7 in XRP (14), +4.0 in ZEC (14), +7.1 in TRX (8) and +0.5 in ADA (9).
- **F3:** The swing effect is about the level of the swing, not its widening. The swing standardised against its own past 60 days shows no grading (Spearman 0.06, p 0.57; high third -2.85 %, t -0.65), and neither does the swing against its own 90-day level (Spearman 0.13, p 0.18). This matches the brief's distinction.
- **F4:** The tested idea's 3-day dip condition carries nothing. In rising calm grid cases, the deepest 3-day-fall third (-7.1 %) had a short excess of +0.44 % (t 0.17). The tested book scored a weighted excess of 0.54 % (t 0.42), a Sharpe of -1.19 and a yearly return of -45.4 %. The dip filter discards the swing signal of F1 and keeps cases where the swing does not separate.
- **F5:** Distance below the 20-day high grades the outcome more strongly than the swing does, and the two overlap (Spearman between them -0.62). Coins 17 % under their high fell 3.66 % more than drift (t 1.80); coins 2 % under rose 6.01 % more (t -1.62); Spearman -0.31 (p 0.0006). In a joint regression on both, distance keeps t -2.14 and the swing drops to t 0.70. Outside rising calm the distance grading vanishes (Spearman -0.05, 733 cases), so it lives in this regime. Nearness to a recent high is already held in rising calm on both sides (035-01.b1, 034-01.b1), so it is not proposed here.
- **F6:** The swing split is not stable year by year. High-swing minus low-swing short excess was +7.2 points in 2020 (49 cases) and +1.0 in 2021 (30 cases), but -5.5 in 2019, where only 1 low-swing case exists. 2016 has only 1 high-swing case. The rising calm short sample is thin: 150 grid cases on 84 days in total.

## Ideas
- `134-03.g1_calm-uptrend-wide-swing-fades` (from F1, F2, F3, F4): In a rising calm market, the larger a coin's average absolute daily move over the past 20 days, the more its price falls relative to its normal drift over the next 7 days.
- `134-03.g2_wide-swing-slipped-coin-falls` (from F1, F2, F5): In a rising calm market, the larger a coin's average absolute daily move over the past 20 days and the further its close sits below its highest high of the past 20 days, the more its price falls over the next 7 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

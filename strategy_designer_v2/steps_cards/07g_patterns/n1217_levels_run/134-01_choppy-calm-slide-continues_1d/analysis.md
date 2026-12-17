---
line: 7.g patterns
backtest: 134-01_choppy-calm-slide-continues_1d
idea tested: 134-01_choppy-calm-slide-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4147 USD
---
## Findings
- **F1:** In choppy calm markets the slide does not reliably continue: on the 10-day non-overlapping grid, cases after a negative 20-day return were -3.88 % below drift (33 cases, plain t -2.14), but when the 20-day return is scaled by volatility the deepest tercile is only -4.15 % (24 cases on 18 days, day-clustered t -1.26), against -1.06 % and -1.10 % for the other two terciles, with no grading (Spearman rho of the 20-day return against the 10-day excess move 0.079, p 0.51, 71 cases). This matches the verdict's t of 0.80.
- **F2:** The book gained nothing on its active coin-days: mean daily return -0.047 % against the coin's +0.101 % (389 coin-days, t -0.39), and its per-coin means are split in sign: XMR +0.23 % (105 days), ETH -0.035 % (96 days), XRP -0.16 % (58 days).
- **F3:** Calm markets as a whole sit below the coin's drift over 10 days: -1.61 % (322 cases, 144 days, day-clustered t -1.24, 39.8 % above 0). Agitated markets sit above it: +2.04 % (261 cases, 102 days, t 1.00).
- **F4:** The calm gap is not stable across time. By year it is -8.0 % in 2018 (t -2.38) but +16.6 % in 2017 (t 1.83) and +4.1 % in 2020 (t 1.10). By window it swings from -9.2 % (w8) to +17.8 % (w6). The only coin with a clear effect is LTC, at -4.3 % (92 cases, t -2.95).
- **F5:** Falling calm 10-day cases read -4.43 % after a down 20-day stretch (75 cases, plain t -3.31) but only -2.57 % with the cases of one day taken together (139 cases, 67 days, t -1.43). Splitting by 60-day depth shows no grading (deep -3.80 %, mid -5.82 %, shallow -4.52 %). Falling calm shorts are already held on the map (8 strategies).
- **F6:** In falling agitated markets, a negative 20-day return was followed by +7.12 % over 10 days (27 cases, plain t 2.10). This is the rebound the map already holds (7 falling agitated long strategies).
- **F7:** Across all regimes, the top 20-day-return quintile beat drift by +6.48 % over 10 days (118 cases, t 2.75) and the bottom one trailed it by -2.27 % (t -1.42). This is plain momentum, already held by strategies that act in every regime.
- **F8:** The other angles showed nothing beyond what chance gives over this many cuts. After a one-day move scaled by volatility, the 3-day excess t ranges from -0.53 to 1.43. By weekday it ranges from -1.85 to 2.18, with one of seven past 2. The volatility terciles have |t| ≤ 0.77. The short-to-long volatility ratio within each agitation level has |t| ≤ 1.78.

## Ideas
- No ideas: I looked at about forty cuts (forecast depth, regimes, volatility level and its change, one-day shocks, weekday, year, window, coin, the book's active days). Nothing new stood out once the cases of one day were counted together and the number of angles was accounted for: the choppy calm slide does not continue in a graded way (F1, F2), the calm-market drag is unstable across years and coins (F3, F4), and the patterns that did reach t ≥ 2 are already on the regime map (F5, F6, F7).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

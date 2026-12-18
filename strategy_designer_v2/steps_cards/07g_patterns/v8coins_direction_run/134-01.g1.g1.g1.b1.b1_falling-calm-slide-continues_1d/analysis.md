---
line: 7.g patterns
backtest: 134-01.g1.g1.g1.b1.b1_falling-calm-slide-continues_1d
idea tested: 134-01.g1.g1.g1.b1.b1_falling-calm-slide-continues
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4617 USD
---
## Findings
- **F1:** In choppy calm, the coin's distance from its 200-day mean (log, in 20-day usual moves) grades the next 10 days' drift-adjusted short-side return monotonically: lowest quartile +7.1 % (t 2.59, 17 non-overlapping cases), second +6.3 % (t 3.42, 24), third -0.8 % (t -0.19, 22), highest -4.8 % (t -1.19, 16). Coins furthest below their mean keep falling, and those above it do not.
- **F2:** In falling calm, a sharp fall (at least 2 usual daily moves) followed by a two-day slide below the fall's close was followed by a short-side drift-adjusted fall that grows with the horizon: +9.6 % over 5 days (t 4.16, 16 cases), +11.6 % over 10 (t 3.72, 15) and +19.7 % over 20 (t 3.37, 13). A bounce instead was followed by +0.9 %, +0.3 % and +2.7 % (t 1.24, 0.23, 0.85; 18, 18 and 14 cases).
- **F3:** Inside the slides of F2, the depth of the slide does not grade the fall at this sample size: deep tercile +9.1 % (6 cases), middle +13.6 % (5), shallow +9.8 % (6). The step-5 split also shows only +1.1 % between its halves.
- **F4:** Falling calm leans down by itself. Every quintile of the 5-day scaled return showed a 10-day drift-adjusted long return between -1.6 % and -2.9 % (t -1.3 to -1.9, 62 to 89 cases each). Two-day slides with no sharp fall before them gave the short side +1.0 % to +3.4 % by quartile (t 0.6 to 2.0, about 70 cases each), not graded and far below F2's +11.6 %.
- **F5:** The book's 28 trades made 113 % in summed net percent, with a median trade of +0.36 % and half of them positive. The top 3 trades made 83.8 of that and the worst 3 lost 27.1, and only LTC (12 trades), XMR (13) and XRP (3) traded. The profit is concentrated, which is consistent with the failed Calmar (0.17).
- **F6:** I also looked at sharp-fall and sharp-rise days by regime, 5- and 10-day scaled-return quantiles, the 20/90-day volatility ratio in falling calm, and weekday by agitation. Nothing else stood out beyond what that many angles produce by chance. Falling agitated's positive long drift (lowest 5-day quintile +9.6 %, t 3.15) is already held by 7 strategies on the map.

## Ideas
- `134-01.g1.g1.g1.b1.b1.g1_choppy-calm-deep-discount-fades` (from F1): In a choppy calm market, the further a coin's close sits below its 200-day mean, measured in its usual moves, the larger its fall over the next ten days.
- `134-01.g1.g1.g1.b1.b1.g2_calm-failed-rebound-twenty-days` (from F2, F3, F5): In a falling calm market, after a one-day fall that is sharp against the coin's usual daily move, the further the coin's close two days later sits below the fall day's close (in usual daily moves), the larger its fall over the next twenty days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

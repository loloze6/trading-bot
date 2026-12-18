---
line: 7.b inconclusive
backtest: 134-01.g1_calm-sharp-fall-recovery-shortfall_1d
idea tested: 134-01.g1_calm-sharp-fall-recovery-shortfall
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2466 USD
---
## Findings
- **F1:** The idea's own situation, a sharp fall followed by a two-day slide in calm, carries the effect clearly in the explore half: the short-side excess 10-day return is +9.3 % (t 3.02, 22 cases on 16 days, 82 % positive), while sharp falls that rebounded give +1.5 % (t 0.60, 31 cases on 19 days).
- **F2:** The effect is graded as the idea says: over all 43 calm sharp-fall events, the 2-day move after the fall ranks against the later short-side excess with Spearman -0.391 (p 0.009), so a deeper slide comes with a larger later fall. By quartile of the 2-day move, the deepest slides give +11.7 % (t 2.21, n 12) and the firmest rebounds give -3.9 % (t -1.49, n 12).
- **F3:** The step 5 result is on the predicted side but short of the bar (+2.84 %, t 1.92, 131 cases on 72 days; size +3.09 %, t 2.09, 7.8 times the 0.31 % trade cost), so the problem is too few cases, not cost or sign. In the explore half the slide cases come almost all from three coins (LTC 9, XMR 8, XRP 3; DOGE and TRX 1 each). The brief's CRV, GRT and FIL are not in the data, and many available coins (BTC, ETH, ZEC, LINK, SOL, AVAX, NEAR and others) were not run.
- **F4:** The move keeps building past the plan's horizon: on slide cases the excess is +3.6 % at 3 days (t 1.80), +5.5 % at 5 (t 2.55), +9.3 % at 10 (t 3.02) and +14.5 % at 20 (t 3.06). So the 10-day horizon captures the effect but not all of it.
- **F5:** Part of the effect is a generic calm-market continuation. A two-day slide with no sharp fall before it also gives +4.0 % (t 2.89, 92 cases), which is under half the +9.3 % after a sharp fall. The effect is also concentrated in falling trends (+12.0 %, t 2.88, 14 of 22 cases) against choppy (+3.7 %, n 4) and rising (+5.4 %, n 4), though these counts are too small to split on.

## Ideas
- `134-01.g1.b1_calm-failed-rebound-more-coins` (from F1, F2, F3): In a calm market, after a one-day fall that is sharp against the coin's usual daily move, the less the coin has recovered two days later (its close then against the fall day's close, in usual daily moves, from a strong rebound down to a further slide), the larger its fall over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

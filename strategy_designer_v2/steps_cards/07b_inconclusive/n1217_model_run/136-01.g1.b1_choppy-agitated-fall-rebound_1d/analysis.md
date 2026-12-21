---
line: 7.b inconclusive
backtest: 136-01.g1.b1_choppy-agitated-fall-rebound_1d
idea tested: 136-01.g1.b1_choppy-agitated-fall-rebound
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3846 USD
---
## Findings
- **F1:** The test's result is on the predicted side but short of the bar: a forecast-weighted mean unusual 2-day move of +0.78 % with t 1.44 (473 cases, 316 days). The test already used all 19 coins and folds A to D, so no more data is available.
- **F2:** In the explore half, choppy agitated, 2-day grid, the rebound appears only after falls larger than the coin's usual daily move. Falls of 0 to 0.5 swings were followed by -0.10 % (t -0.11, n 61) and falls of 0.5 to 1 by +0.23 % (t 0.17, n 47). Falls of 1 to 1.5 were followed by +5.70 % (t 2.38, n 19) and falls of 1.5 to 2 by +8.65 % (t 3.07, n 7). By quartile, the top quartile averaged +4.93 % against +0.89 % to -1.51 % for the other three.
- **F3:** Because the rise grows faster than the fall, weighting matters on the same 136 cases. The plan's forecast weighting gives t 1.47. Weighting by the fall itself gives +2.81 % with t 2.04. Weighting by the fall squared gives +4.12 % with t 2.69. Weighting by the fall beyond one swing gives +6.33 % with t 3.15 (28 cases, 23 days).
- **F4:** The forecast's 60-value standardisation pulls weight toward small falls even though it ranks cases almost like the raw fall (Spearman 0.96). This dilutes the large-fall cases that carry the effect.
- **F5:** The effect lives in the agitated half of choppy markets.
- **F6:** The rebound does not depend on where the day closed in its range, though it rests mainly on two coins.

## Ideas
- `136-01.g1.b1.b1_choppy-agitated-convex-fall-rebound` (from F1, F2, F3, F4, F5, F6): In a choppy, agitated market, a coin's rise over the next two days grows faster than its one-day fall, measured in units of its 20-day swing of daily returns, wherever the day closed in its range. A fall twice as deep brings about four times the rise, so the rebound is concentrated in the falls that stand out from the usual daily move.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

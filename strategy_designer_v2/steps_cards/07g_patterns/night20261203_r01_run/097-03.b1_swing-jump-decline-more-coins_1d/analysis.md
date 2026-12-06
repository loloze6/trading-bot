---
line: 7.g patterns
backtest: 097-03.b1_swing-jump-decline-more-coins_1d
idea tested: 097-03.b1_swing-jump-decline-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4034 USD
---
## Findings
- **F1:** The trades lost on every coin: mean trade return before fees was -5.2 % on BTC (93 trades, 33 % won), -5.8 % on ETH (39, 21 % won), -5.0 % on XMR (25, 20 % won), -8.9 % on XRP (14, 36 % won) and -1.0 % on ZEC (30, 30 % won). Each trade was held about 8 to 10 days.
- **F2:** In the rising agitated regime, the coin's 10-day move against its normal drift averaged -1.1 % on the short side (t -0.59, 135 non-overlapping cases), so these coins rose slightly more than usual. By window, that move ranged from -9.9 % (w16, 41 cases) to +13.5 % (w7, 4 cases), with no consistent sign.
- **F3:** On the regime's days the coins rose +0.46 % a day on average (1,408 coin-days). The book was short on days when the coin rose +0.25 % a day (768 coin-days), so the filter removed only part of the uptrend's drift it was shorting into.
- **F4:** Fall depth does not grade what follows. Measured against the coin's 20-day swing, I tested 2- to 10-day falls on horizons of 3 to 10 days, 20 pairs in all. In 19 of 20, the depth-weighted short-side unusual move had |t| under 1.1. The one Spearman rho between depth and the move with p < 0.05 (7-day fall, 10-day horizon: rho 0.31, p 0.033, 49 cases) is what chance gives among 20 tries.
- **F5:** Over all regime bars the 3-day return ranks against the next 5 days' short move with Spearman -0.146 (p 0.027, 231 cases), but this is not monotone across quintiles. From the deepest fall to the largest rise, the short-side unusual 5-day moves were +0.5 %, +2.3 %, -4.1 %, +0.4 % and -5.3 % (about 46 cases each). Among falls only, the rank by year switches sign: 2017 +0.10, 2019 -0.30, 2020 +0.08, 2021 -0.03.
- **F6:** Nine other angles showed nothing that stands out from chance:

## Ideas
- No ideas: I looked at the tested idea's swing jump, at 2- to 10-day falls on four horizons, and at close position, range, volume, distance from the 20-day high, weekday, window and year. In rising agitated markets none of them graded a further short-side decline beyond what chance gives across that many angles (F4–F6), and the coins drifted up more than usual there (F2, F3).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

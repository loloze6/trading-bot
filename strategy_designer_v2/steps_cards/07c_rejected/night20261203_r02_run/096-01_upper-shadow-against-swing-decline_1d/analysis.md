---
line: 7.c no effect
backtest: 096-01_upper-shadow-against-swing-decline_1d
idea tested: 096-01_upper-shadow-against-swing-decline
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4298 USD
---
## Findings
- **F1:** The tested effect is absent and leans the wrong way. The verdict's short-signed unusual 3-day move is -0.20 % (t -0.53, 514 days, 762 cases), and the larger-forecast half did 0.60 % worse than the smaller half. On all choppy calm days of the explore half, the longer the upper shadow, the higher the next returns. The Spearman correlation with the short-signed 3-day move is -0.14 (p 0.12, 134 cases). At 1 day, the longest-shadow quartile returned +0.31 % against the drift and the shortest -0.72 % (Welch t 1.96, 409 cases).
- **F2:** Even where shorts paid, the shadow's length does not grade the fall; the earlier fall carries it. On shadow days after a 10-day fall, the short-signed 5-day move was +3.5 % (t 1.89, 28 days, 36 cases). That move was not larger after larger falls (rho -0.008, p 0.96). It was larger for the shorter half of shadows (+6.1 %, 18 cases) than for the longer half (+0.96 %, 18 cases).
- **F3:** Instead, choppy calm days in general were followed by falls beyond the coin's normal drift, growing with the horizon. The short-signed unusual move was +0.93 % at 3 days (t 1.21, 90 days), +2.04 % at 5 days (t 1.83, 56 days) and +4.0 % at 10 days (t 1.85, 28 days). It was positive in 71 %, 64 % and 62 % of coin-windows respectively.
- **F4:** That fall is graded by how low the close sits in its recent range.
- **F5:** The prior fall itself continues, more weakly. The 20-day return has rho -0.29 with the short-signed 10-day move (p 0.068): the quartile with the largest prior fall saw +8.0 %, against +1.9 % for the largest prior rise. The 5-day return has rho -0.18 at 5 days (p 0.10).
- **F6:** Size against cost: the 10-day short-signed unusual move on choppy calm days (+4.0 %, and +8.9 % in the lowest range quartile) is about 12 to 26 times the 0.34 % cost of a trade. The tested idea's total move was -0.42 %, which is -1.2 times that cost.

## Ideas
- `096-01.c1_far-below-range-top-falls` (from F1, F3, F4, F6): In a choppy, calm market, the further a coin's close sits below its highest high of the past 20 days, measured against its average daily high-to-low range over the past 30 days, the larger the coin's fall over the next 10 days.
- `096-01.c2_choppy-calm-fall-continues` (from F2, F3, F5, F6): In a choppy, calm market, the larger a coin's fall over the past 20 days, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.c no effect
backtest: 133-01.b1.b1_fast-drop-through-tested-low_1d
idea tested: 133-01.b1.b1_fast-drop-through-tested-low
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6385 USD
---
## Findings
- **F1:** On the explore half (w1 to w18), the strategy's own short bets were right at 5 days: the unusual move was -2.43 % long, so +2.43 % in the short's direction, with t 2.08 over 91 cases on 78 days. On all windows the verdict reads only +0.54 % with t 0.87, so the later windows did not show the effect, and the market there reverted the fall.
- **F2:** The effect sits entirely in the sharp falls into the low. At 5 days, the two sharpest quarters of the 5-day fall (falls deeper than about -3.5 %) fell a further -3.78 % unusual (t -1.89, 29 cases) and -3.90 % (t -2.71, 38 cases). The two mildest quarters moved -0.06 % (t -0.03) and -0.44 % (t -0.32), with 59 % and 54 % of cases up.
- **F3:** The calm part of the falling market carried the effect. In falling calm, the 5-day unusual move was -3.29 % (t -2.31, 63 cases, 54 days). On bars whose agitation was unknown it was -0.85 % (t -0.45, 23 cases).
- **F4:** The number of tests does not weaken a level. In a falling market, a close back at a swing low broke 2 % below it within 5 days at about the same rate whatever the count: 64.5 % after 1 test (93 cases), 59.4 % after 2 (32), 61.1 % after 3 (18). The 5-day unusual move after one test, -3.22 % (t -2.02, 54 cases), was as large as after several. So any fall that follows comes from the fall into the level, not from wear of the level.
- **F5:** My own rebuild of the situation (falling market, at least 3 touches) points the same way, on very few cases. The sharpest and middle thirds of the 5-day fall went on falling: at 5 days by -9.6 % (t -4.85) and -15.2 % (t -3.89), at 10 days by -18.8 % (t -3.31) and -20.2 % (t -3.72), with 6 to 7 cases each. The mildest third moved +0.9 % at 5 days.
- **F6:** At longer horizons, the mildest drifts onto the low turned up. The mildest quarter gained +6.0 % in total at 10 days (65 % of cases up) and +6.1 % at 20 days. The rank correlation between the 5-day fall and the next 10 days was +0.19 (p 0.12, 69 cases), so sharper falls were followed by lower returns.
- **F7:** The effect differs by coin at 5 days: XRP fell -3.14 % unusual (t -2.34, 23 cases), XMR -2.85 % (t -1.34), and LTC only -0.49 % (t -0.25). Against costs, the explore-half bets had a total move of -1.03 % per case at 5 days, about 3 times the 0.33 % cost of a trade.

## Ideas
- `133-01.b1.b1.c1_tested-low-in-calm-decline` (from F1, F2, F3): When a coin's price comes back down to a low it has bounced from several times over the past 90 days, it falls over the next 5 days, and the sharper its fall into that low over the past 5 days, the larger the fall, only while the coin is in a falling, calm market.
- `133-01.b1.b1.c2_sharp-drop-longer-follow-through` (from F2, F5, F6): When a coin's price comes back down to a low it has bounced from several times over the past 90 days, the sharper its fall into that low over the past 5 days, the further it falls over the next 10 days, while the coin is in a falling market.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 133-01.c1_heavy-volume-upper-sweep-continues_4h
idea tested: 133-01.c1_heavy-volume-upper-sweep-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4465 USD
---
## Findings
- **F1:** The theme's effect is not in these bars. After an upper sweep (the high above the prior 6-bar high, the close back below it), the coin's 3-bar excess return in the long direction is −5.2 bp (t −0.43, 2548 non-overlapping cases), which is no fall back into the range. After a lower sweep it is −3.6 bp long (t −0.26, 2265 cases), which is no rebound either. The tested idea read the same: +0.03 % unusual move, t 0.50, strength 0.003.
- **F2:** The grading the brief names runs against it, and not significantly. For upper sweeps by depth of pierce, the quintiles are −8, −5, −25, −1 and −9 bp with no slope. For how far back the bar closed, the shallowest close-back quintile gives −49.5 bp (t −2.61) and the deepest gives +18.0 bp (t 0.58). That is a rise after deep reclaims, not the fall the brief predicts. For volume, the middle quintile gives −55.1 bp (t −3.11) and the top gives +28.3 bp (t 1.08), so the pattern is not monotone.
- **F3:** A 4h bar that closes beyond the prior 24-hour high continues up over the next 12 hours. Its excess return is +37.4 bp (t 2.15, 2713 cases) and its total move is +54.4 bp. On the same grid, a bar that pierces the high and closes back inside gives −5.2 bp. So whether the bar closes beyond or back inside does matter.
- **F4:** That continuation grows with how far beyond the old high the bar closed, scaled by the coin's 30-bar mean range. By quartile, the excess is −15.2, −14.4, +5.0 and +154.3 bp, with t 2.78 in the top quartile (652 cases). Its total move there is +171 bp, 5.5 times the 0.31 % cost of a trade.
- **F5:** The continuation also grows with the bar's volume against its prior 30 bars. By quartile, the excess is −34.4, −8.4, +25.3 and +147.3 bp, with t −2.13 at the bottom and +2.62 at the top (652 cases each).
- **F6:** The continuation does not last past 12 hours. Over 24 hours, closes beyond the high give −24.2 bp (t −0.78, 1223 cases); over 48 hours they give −3.4 bp (t −0.06, 643 cases). On the 24-hour grid the excess is −82 to −98 bp in 2018, 2019 and 2021, and +286 bp in 2017. The effect is short-lived and uneven across years.
- **F7:** The mirror case does not show it. A close below the prior 24-hour low gives +9.7 bp in the long direction over 12 hours (t 0.51, 2447 cases), with no continuation down. Only its calm-agitation subset over 48 hours stands out, at +210.6 bp long (t 3.24, 218 cases). Its depth quartiles there are not graded (73, 85, 18 and 29 bp), and I read it as one of about 200 groups examined, not as a finding to build on.

## Ideas
- `133-01.c1.g1_far-close-above-high-continues` (from F3, F4, F6, F1): When a 4-hour bar closes above the highest high of the coin's previous 24 hours, the price keeps rising over the next 12 hours. The rise is larger the farther above that high the bar closed, measured against the coin's usual bar range of the previous five days.
- `133-01.c1.g2_heavy-volume-high-break-continues` (from F3, F5, F6): When a 4-hour bar closes above the highest high of the coin's previous 24 hours, the price keeps rising over the next 12 hours. The rise is larger the heavier the bar's volume is against the coin's bars of the previous five days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

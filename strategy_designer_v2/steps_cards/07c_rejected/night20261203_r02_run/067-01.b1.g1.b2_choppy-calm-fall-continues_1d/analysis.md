---
line: 7.c no effect
backtest: 067-01.b1.g1.b2_choppy-calm-fall-continues_1d
idea tested: 067-01.b1.g1.b2_choppy-calm-fall-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4136 USD
---
## Findings
- **F1:** In choppy calm markets the coins kept falling after a 30-day fall, but by about the same amount whatever the depth. On the offset-0 grid, falls were followed by a 10-day excess return of -8.94 % (t -3.13, 14 cases). The slope on the forecast was the wrong way (t -1.79, 104 cases). Across the ten grid offsets, the correlation of the 30-day return with the 10-day excess return ranged from -0.48 to +0.13 (each about 11 to 14 cases).
- **F2:** Among the falls, the deepest quartile of 30-day returns (mean -31 %) was followed by only -3.5 % of 10-day excess return. The middle quartiles fell more (-12.0 % and -18.1 %) and the shallowest fell -6.8 % (31 overlapping cases each). Measured against the 90-day swing, the deepest falls were followed by +0.2 % and the shallowest by -13.3 %. So the grading by depth points the other way.
- **F3:** What graded the continued fall was the coin's 60-day return. Among the 30-day falls in choppy calm, its correlation with the next 10-day excess return was negative at every grid offset (-0.23 to -0.89, eight of ten offsets below -0.6, about 12 cases each). A coin that still held more of its earlier two-month gain while sliding over the past month fell more over the next 10 days.
- **F4:** Here the choppy calm market drifted down whatever the past month did. After a 30-day rise, the 10-day excess return was -3.19 % (t -1.65, 34 cases), and every 30-day-return quintile had a negative 20-day excess return (-3.7 % to -21.6 %). The pooled positive correlation of the 30-day return with the 10-day move (r 0.34, 35 cases) comes mostly from that level gap.
- **F5:** The past week also ranked the next 10 days in choppy calm. The 7-day return correlated 0.26 with the 10-day excess return (45 cases). The two lowest 7-day quintiles (-16.1 % and -5.9 %) were followed by -8.5 % and -11.1 %; the middle quintile by -0.7 % and the top one (+17.7 %) by +1.2 %.
- **F6:** The evidence is thin and concentrated in one place. There are 4 coins (BTC, LTC, XMR, ADA), and choppy calm covers 460 coin-days, 199 of them in window w18. Short cases by year are 11 in 2021, 4 in 2019 and 3 in 2020.

## Ideas
- `067-01.b1.g1.b2.c1_rally-rolling-over-continues` (from F3, F2, F1): In a choppy, calm market, after a coin has fallen over the past 30 days, the higher its 60-day return still is, the more it keeps falling over the next 10 days.
- `067-01.b1.g1.b2.c2_weak-week-keeps-falling` (from F5, F4): In a choppy, calm market, the larger a coin's fall over the past 7 days, the more it keeps falling over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 135-01_heavy-volume-fall-rebounds_1h
idea tested: 135-01_heavy-volume-fall-rebounds
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4251 USD
---
## Findings
- **F1:** The tested forecast's whole effect sits in its top fifth. On the 48-hour grid, the top quintile of falls with a forecast above 0 earned an unusual move of +1.63 % (total +2.36 %, t 2.43, 406 cases on 224 days). The four lower quintiles earned -0.31 %, +0.47 %, -0.57 % and -0.10 %, with every t between -1.15 and +0.38. All 2031 falls together earned only +0.22 % (t 0.56).
- **F2:** The top-quintile rebound pointed the same way in every year of the explore half: +3.82 % in 2017, +2.17 % in 2018, +1.70 % in 2019, +0.88 % in 2020 and +1.63 % in 2021 (21 to 124 cases a year). It was positive on 8 of 10 coins, with ATOM the strongest at +6.70 % (t 4.10, 37 cases).
- **F3:** Measured on the top quintile, the rebound is clearest at the plan's own horizon. At 24 hours it was +1.16 % (t 2.12, 824 cases), at 48 hours +1.63 % (t 2.43), at 96 hours +2.05 % (t 1.58, 209 cases) and at 168 hours +1.16 % (t 0.69). So it plays out over one to two days and fades by a week.
- **F4:** Volume matters mostly in the largest falls. In the largest-fall fifth by size against the 30-day usual move, the heaviest-volume third earned +1.61 % unusual over 48 hours (355 cases), against +0.20 % for the middle third (232 cases) and -0.27 % for the lightest third (130 cases). The middle size quintiles earned -1.09 % (t -2.31) whatever their volume.
- **F5:** The top-quintile move is large against the cost, and the plain book's average case is not. The top quintile's total move per case (+2.36 %) is 6.9 times the 0.34 % cost of a trade, and its unusual move (+1.63 %) is 4.8 times. The book as tested is in a position on 93 % of days, and its average case moves +0.49 % total and +0.18 % unusual (t 1.15), only 0.5 times the cost in unusual move.
- **F6:** Two other cuts do not stand out once the number of angles is counted, so I draw no idea from them.

## Ideas
- `135-01.g1_extreme-heavy-fall-rebound` (from F1, F2, F3, F4, F5): After a 24-hour fall, the rebound over the next two days grows much faster than in proportion to the fall's size against the coin's usual daily move over the past 30 days, multiplied by its 24-hour volume against the coin's average day over the past 30 days. Ordinary falls are followed by about the coin's usual drift, and the rare falls that are both very large and very heavy rebound by several times a usual day's gain.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

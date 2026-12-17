---
line: 7.b inconclusive
backtest: 133-01_much-tested-low-gives-way_1d
idea tested: 133-01_much-tested-low-gives-way
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5451 USD
---
## Findings
- **F1:** The main measure is on the idea's side but too small to show clearly: the unusual 5-day move is +0.45 % per case (t 1.19, 870 cases on 635 days, step 5), and +0.81 % (t 1.25, 225 cases on 206 days) on the explore half, a strength of only 0.028 of the coin's usual 11.99 % 5-day move.
- **F2:** The effect is present only while the coin is in a falling market. There the unusual 5-day move is +2.06 % (t 2.02, 91 cases on 86 days). In a choppy market it is +0.87 % (t 0.85, 68 cases), and in a rising one it turns against the idea, at −0.98 % (t −0.81, 66 cases).
- **F3:** In a falling market the effect holds across windows and short horizons: the case mean is positive in 10 of the 12 explore windows, and the unusual move is +1.58 % (t 2.02) over 3 days and +2.06 % (t 2.02) over 5 days. It fades to +2.37 % (t 1.38) over 10 days and +3.68 % (t 1.54) over 20 days.
- **F4:** The grading by number of tests runs backwards. Step 5's supporting check gives upper minus lower half of tested_low at −0.68 %. Inside falling markets, the lower half of tested_low gives +3.22 % (t 2.53, 47 cases) against +0.83 % (t 0.53, 44 cases) for the upper half.
- **F5:** Agitation also splits the effect. Cases in agitated markets move against the idea, at −3.69 % (t −2.29, 38 cases), while calm markets give +0.64 % (t 0.69, 107 cases).
- **F6:** The market's own rise drowns what is left. The coin's normal drift is −0.61 % per case in the short direction, so the total move is −0.16 %, which is −0.5 times the 0.33 % cost of a trade. The unusual move alone is 1.4 times that cost. Over 10 and 20 days the total move falls to −2.51 % (t −2.27) and −4.80 % (t −2.39).
- **F7:** The strongest short forecasts carry most of what exists. The top quartile of forecast strength gives +2.63 % (t 2.15, 58 cases), while the other three quartiles lie between −0.11 % and +0.42 %.

## Ideas
- `133-01.b1_tested-low-breaks-when-falling` (from F2, F3, F4, F6, F7): When a coin's price comes back down to a low it has bounced from several times over the past 90 days, it falls over the next 5 days, and the more often that low has been tested before, the larger the fall, only while the coin is in a falling market.
- `133-01.b2_tested-low-more-coins` (from F1, F6): When a coin's price comes back down to a low it has bounced from several times over the past 90 days, it falls over the next 5 days, and the more often that low has been tested before, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

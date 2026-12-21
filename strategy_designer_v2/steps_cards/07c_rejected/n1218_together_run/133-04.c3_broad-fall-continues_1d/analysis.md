---
line: 7.c no effect
backtest: 133-04.c3_broad-fall-continues_1d
idea tested: 133-04.c3_broad-fall-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4156 USD
---
## Findings
- **F1:** The tested situation shows no continuation. Over 5 days the mean unusual move in the short direction is -0.48 % with a day-clustered t of -0.78 (290 case-days). The size reading is +0.42 % with t 0.96 over 707 days, which is 0.027 of a usual 12.2 % move. The larger-share half falls less than the smaller-share half (difference -0.25 %).
- **F2:** The grading points against the idea. In the agitated regime, the correlation between the share of coins falling and the unusual 5-day return is +0.27, so the broader the fall, the higher the coin ends. Agitated cases with a share of 0.5 to 0.8 end -8.36 % against the drift (20 cases), while those with a share above 0.8 end only -2.47 % (62 cases).
- **F3:** On the next day, the coin bounces when nearly all the others fell with it. A coin down over 3 days with more than 80 % of the others down gains +0.91 % above its drift (t 2.01, 988 cases). When 50 % to 80 % of the others fell, it loses -0.64 % (t -1.68, 410 cases). The day-clustered t of the broadest group is 1.20 in agitated and 1.39 in unknown-regime days, and -0.45 in calm.
- **F4:** Over 5 days the deepest broad falls rebound and the milder ones continue. Within the situation, the quartile with the deepest mean 3-day fall of the other coins gains +2.46 % above drift (t 2.26, 65 cases). The next quartile loses -6.03 % (t -4.31, 57 cases). The coin's own deepest-fall quartile gains +2.48 % (t 1.44, 64 cases).
- **F5:** The only continuation is narrow and concentrated in one window, so it is not a stable effect. It shows in the agitated regime (-3.91 %, day-clustered t -1.72, 82 cases on 29 days) and in rising agitated (-7.90 %, t -2.37, 37 cases on 19 days). Within the agitated cases it comes mostly from w17 (-8.60 %, 33 cases on 9 days) and 2021 (-6.31 %), while w13 to w15 and 2020 are flat to positive (+0.15 % to +1.07 %).
- **F6:** Sizes against cost: the next-day rebound after the broadest falls (+0.91 %, F3) and the 5-day rebound after the deepest falls (+2.46 %, F4) are 2.8 and 7.5 times the 0.33 % cost of a trade. The tested short's total move of -0.28 % does not cover that cost.

## Ideas
- `133-04.c3.c1_broad-fall-rebounds-next-day` (from F3, F2, F6): When a coin has fallen over the last 3 days together with most of the run's other coins, it rises back over the next day, and the rebound is larger the larger the share of coins that fell with it.
- `133-04.c3.c2_deep-broad-fall-reverts` (from F4, F2, F6): When a coin has fallen over the last 3 days together with most of the run's other coins, it rises back over the next 5 days, and the rebound is larger the deeper the other coins' average 3-day fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.b inconclusive
backtest: 134-01.g1.b1_calm-failed-rebound-more-coins_1d
idea tested: 134-01.g1.b1_calm-failed-rebound-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3913 USD
---
## Findings
- **F1:** Step 5's result is on the predicted side but just short of the bar: the forecast-weighted mean short-direction 10-day excess is +2.91 % with t 1.97 over 119 cases on 70 days. The size of the move is +3.09 % (t 2.09), 0.207 of a usual 10-day move and 10 times the 0.31 % cost of a trade. The record ran on only 7 coins (LTC, XMR, XRP, ADA, DOGE, ALGO, TRX), while the idea names 19, so BTC, ETH, ZEC, LINK, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO and ONDO were not used.
- **F2:** In the explore half, the plan's cases show a mean 10-day short excess of +7.31 % with t 2.49 (24 cases, 19 days). Rebuilt from prices, calm sharp-fall events that slid over the next two days (2-day z < 0) were followed by excess falls of +8.11 % at 10 days (t 3.11, 27 cases, 19 days) and +15.45 % at 20 days (t 3.67, 26 cases). Events that rebounded (z ≥ 0) were followed by only +1.28 % at 10 days (t 0.54, 32 cases).
- **F3:** The grading inside the slides is absent. The correlation of the 2-day z with the 10-day excess fall is 0.03 among slides, and the plan's cases give 0.06 for forecast against excess. By forecast tercile the excess runs +0.77 %, +15.97 %, +5.17 % from smallest to largest, which matches step 5's negative slope (−0.00048) that alone kept a positive t from confirming. Across all events, including rebounds, the correlation is −0.39: the separation is slide against rebound, not deeper slide against shallow slide.
- **F4:** The effect sits in a falling trend. Slides in falling calm bars give +10.86 % at 10 days (t 3.31, 18 cases, 13 days), against +1.77 % in rising calm (t 0.39, 5 cases) and +3.69 % in choppy calm (t 1.19, 4 cases). The plan's cases split the same way: falling +11.20 % (t 3.07, 16 cases), rising −0.70 % (t −0.28, 6 cases).
- **F5:** The excess grows with the horizon. For slides it is +4.24 % at 3 days, +5.08 % at 5, +8.11 % at 10 and +15.45 % at 20, with t rising from 2.25 to 3.67.

## Ideas
- `134-01.g1.b1.b1_calm-failed-rebound-all-coins` (from F1, F2): In a calm market, after a one-day fall that is sharp against the coin's usual daily move, the less the coin has recovered two days later (its close then against the fall day's close, in usual daily moves, from a strong rebound down to a further slide), the larger its fall over the next ten days.
- `134-01.g1.b1.b2_falling-calm-failed-rebound-slide` (from F2, F3, F4, F5): In a falling, calm market, after a one-day fall that is sharp against the coin's usual daily move, the less the coin has recovered two days later (its close then against the fall day's close, in usual daily moves, from a strong rebound down to a further slide), the larger its fall over the next twenty days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.b inconclusive
backtest: 104-02_up-day-open-at-low_1d
idea tested: 104-02_up-day-open-at-low
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3914 USD
---
## Findings
- **F1:** The tested 3-day effect shows weakly in the explore windows. On the plan's non-overlapping 3-day grid, the forecast's slope on the 3-day excess return has a day-clustered t of only 0.54 (150 cases, 100 days), and the open's nearness to the low has t 0.47. On all up days in the regime, nearness has t 0.24 at 3 days, -0.16 at 5 days and -0.05 at 10 days (408, 403 and 388 cases).
- **F2:** The idea's grading shows at the next day, not at 3 days. On the 1-day grid the forecast's slope has t 2.28 (413 cases, 284 days), and nearness has t 1.94. The 1-day excess return rises across forecast quartiles: -0.82 %, -0.89 %, +0.07 %, +1.21 % (about 103 cases each). The 2-day slope is already gone (t 0.17, 211 cases).
- **F3:** At 3 days, what predicts is where the day closes, not where it opens, which is against the brief's claim. Regressing the 3-day excess return on both together gives nearness -0.0077 (t -0.26) and close location -0.067 (t -2.16), with 408 up days. The forecast correlates -0.55 with close location. At 1 day, close location also has a slope of t -2.10.
- **F4:** Up days in the regime do worse than the coin's other regime days, which is why the forecast-weighted mean excess fails (-0.07 %). Over 3 days, up days earn a mean excess of +0.70 % against +1.38 % for down days and +1.01 % for all regime days. Over 1 day, up days earn -0.11 % against +1.03 % for down days.
- **F5:** The 3-day effect is unstable across the data. Up-day nearness quintiles give 3-day excess returns of +1.20 %, -0.66 %, +1.29 %, +2.09 % and -0.40 %, so the top quintile is the worst but one. Across coins, the forecast's 3-day slope runs from t -2.39 (ETH) to t 1.64 (XRP). Across halves it is t 1.47 in w1-12 (31 cases) and t 0.14 in w13-18 (119 cases). Across years it is t -0.37 in 2020 and t 0.76 in 2021.
- **F6:** The size is below the cost of a trade. Over 3 bars the unusual move per case is -0.31 % (t -0.77, 430 days) and the total move is +0.25 %, against a cost of 0.27 % per trade. At 1 day the top forecast quartile's +1.21 % excess is the only move per case in these results that is larger than that cost.

## Ideas
- `104-02.b1_open-at-low-next-day-rise` (from F2, F1, F5): In a choppy, agitated market, on an up day, the nearer the open sits to the day's low, as a share of that day's high-to-low range, the larger the rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

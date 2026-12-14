---
line: 7.c no effect
backtest: 056-01_choppy-agitation-depth-fall_1d
idea tested: 056-01_choppy-agitation-depth-fall
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5211 USD
---
## Findings
- **F1:** In choppy agitated markets the coins did not fall more than usual. On the non-overlapping grids, their return minus the coin's normal drift was +0.88 % over 5 days (t 0.67, 119 cases on 85 days), +0.18 % over 10 days (t 0.08, 61 cases) and +5.45 % over 20 days (t 0.83, 28 cases). The share of falls was 50 %, 49 % and 43 %. The market drifted up with its coins' normal rise, not against it.
- **F2:** The swing excess the idea grades on carries no gradient at any horizon. The slope t of the excess return on the 30-day-to-past-year swing ratio is 0.05 at 5 days, 0.60 at 10 days and 0.02 at 20 days. The highest-swing tercile has a 5-day excess of -0.64 % (t -0.29) and a 10-day excess of -0.40 % (t -0.12), against -0.27 % and +1.23 % in the lowest. Its higher share of falls (60 % and 67 %) does not show in the mean.
- **F3:** The weakness sits where the brief's own text puts it: in coins already down over the past weeks. Over the next 10 days, coins with a negative past 20-day return moved -1.30 % against drift and fell in 67 % of cases (30 cases). Coins with a positive one moved +2.71 % (t 1.06) and fell in only 27 % (26 cases).
- **F4:** The weakness is graded with the depth of the past fall over 5 and 10 days. In the lowest past-20-day-return tercile (mean -26 %), the 10-day excess was -4.88 % (t -1.42, 19 cases, 74 % falls), against +4.43 % and +2.34 % in the middle and top terciles. The slope of the 10-day excess on the past 20-day return was positive (t 1.55), meaning the deeper the past fall, the deeper the next one. Over 5 days the lowest tercile gave -1.51 % (62 % falls) against +2.57 % in the top.
- **F5:** The same continuation shows with the past 10-day return. Its lowest tercile (mean -14 %) moved -3.36 % against drift over the next 10 days (t -1.00, 74 % falls). Its top tercile moved +4.03 % (t 1.44, 25 % falls), and the slope t is 1.74.
- **F6:** The continuation fades by 20 days. The lowest past-20-day tercile then shows +4.32 % (8 cases), so the plan's 20-day horizon measured past it.
- **F7:** The effect is uneven across coins and years. Over 10 days in this regime, BTC moved -3.28 % against drift (t -0.95, 13 cases) and ZEC -2.81 % (t -0.98, 19 cases), while ETH (+5.06 %) and LTC (+4.08 %) rose. By year, the excess was negative in 2018 (-4.8 %), 2019 (-4.6 %) and 2021 (-2.8 %) and strongly positive in 2017 (+14.5 %).
- **F8:** Against cost, the lowest past-return tercile's 10-day move of about -4.9 % is roughly 16 times the 0.31 % cost of a trade. The tested idea's unusual move of +0.26 % was 0.8 times that cost. A short on the past-fall gradient has room to pay if the effect holds; the swing gradient has none.

## Ideas
- `056-01.c1_choppy-agitated-slide-continues` (from F3, F4, F6, F8): In a choppy, agitated market, the deeper a coin's fall over the past 20 days, the larger its further fall over the next 10 days.
- `056-01.c2_choppy-agitated-short-slide-continuation` (from F4, F5, F8): In a choppy, agitated market, the deeper a coin's fall over the past 10 days, the larger its further fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 099-02_range-scaled-slide-continues_1d
idea tested: 099-02_range-scaled-slide-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3613 USD
---
## Findings
- **F1:** In choppy calm bars, on the non-overlapping 5-day grid (88 cases, 61 days), a coin's distance above its lowest close of the past 30 days, in units of its 30-day mean daily range, grades the next 5 days: the day-clustered slope t is +2.66, and the mean excess return runs -4.40 % (nearest third), -3.47 % (middle) and +0.25 % (farthest). It was the strongest of 12 features tried, and the only one with |t| above 2.
- **F2:** The tested measure, depth below the 30-day high, graded more weakly on the same cases (t -1.76; thirds +0.88 %, -3.97 %, -4.38 %). Its signal looks like a weaker copy of nearness to the low, not an effect of its own.
- **F3:** The nearness-to-low pattern repeats on every coin. In the half nearest the low the mean 5-day excess is -5.89 % (BTC, 11 cases), -3.84 % (LTC, 20) and -7.15 % (XMR, 9), against -0.14 %, +0.31 % and +1.36 % in the far half (16, 17 and 11 cases). ADA's 4 cases, all near the low, average -8.17 %.
- **F4:** It also repeats in every year. In the near-low half the 5-day excess is -1.70 % (2016), -6.88 % (2018), -8.91 % (2019), -12.77 % (2020) and -4.37 % (2021). The far half is 0 or positive in 2020 (+1.19 %) and 2021 (+1.47 %).
- **F5:** The grading holds at other horizons, with the same sign. At 3 days: t +2.08 (146 cases, 100 days), thirds -2.54 %, -1.24 %, +0.28 %. At 10 days: t +1.61 (41 cases, 28 days), thirds -8.49 %, -2.60 %, -0.84 %.
- **F6:** Choppy calm bars as a whole fall short of the coins' normal drift: the mean 5-day excess is -2.46 % over 97 cases (69 days) on the explore half. The near-low cases (about -4 % to -6 % per 5 days) are many times the 0.34 % cost of a trade. These are small explore-half samples, so the size is uncertain.

## Ideas
- `099-02.g1_calm-chop-near-low-falls` (from F1, F2, F3, F4, F5, F6): In a choppy calm market, the closer a coin's close sits to its lowest close of the past 30 days, measured in units of its 30-day average daily range, the larger its fall over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

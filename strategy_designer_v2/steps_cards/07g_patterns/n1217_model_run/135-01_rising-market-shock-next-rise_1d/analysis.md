---
line: 7.g patterns
backtest: 135-01_rising-market-shock-next-rise_1d
idea tested: 135-01_rising-market-shock-next-rise
step 5: confirmed
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.6010 USD
---
## Findings
- **F1:** In choppy markets the next day rises more the larger the last day's fall in units of its 20-day usual swing. The slope is +117 bps of excess return per unit of fall (t 6.57 OLS, t 3.06 with one day's cases taken together, 2100 bars on 1087 days). It holds over two days on the non-overlapping grid (+142 bps per unit, t_day 2.65, 1047 cases on 564 days) and fades at three days (t_day 1.53).
- **F2:** In choppy markets the next-day excess return rises steadily as the fall grows. It is +176.95 bps after falls beyond 2 usual swings (n 76, t 1.94) and +131.13 bps after falls of 1 to 2 swings (n 185, t 2.93). Quiet days give -40.07 bps (n 954, t -1.96).
- **F3:** The choppy-market rebound after falls of more than 1 usual swing is positive in 5 of 6 years: 2016 +143, 2018 +232, 2019 +107, 2020 +260 and 2021 +73 bps, with 2017 at -46 bps on 11 cases. It is positive on the five coins with the most cases: ZEC +290 (56), XRP +162 (53), LTC +124 (58), BTC +219 (30) and ADA +117 bps (16).
- **F4:** The choppy rebound does not need a close near the low. Falls that closed in the middle third of the day's range were followed by +282.6 bps (51 cases), against +106.3 bps for closes in the bottom third (205 cases).
- **F5:** Clustered by day, the falling-market slope on fall size is weaker than the choppy one at one day: +24.65 bps (t_day 1.08, 909 days). In rising markets, where the tested idea lives, it is +101.28 bps (t_day 1.88, 1414 days).
- **F6:** In rising markets the tested idea's lift comes mostly from up shocks. The slope on the day's rise in usual swings is +30.70 bps (t_day 3.35, 3872 bars on 1414 days), against t_day 1.88 for the down side. The day-clustered t for down shocks is under 2 in every rising sub-regime: agitated 1.13, calm 0.16.
- **F7:** The rising-market up-shock lift does not carry past the next day. Its slope is t_day 0.42 at two days and 0.76 at three days.
- **F8:** Down shocks in rising markets were followed by negative next-day excess returns in 2016 (-125.5 bps, 19 cases) and 2018 (-151.7 bps, 13 cases). A single year, 2021 (+844.8 bps, 67 cases), carries most of the down side's mean.
- **F9:** Other angles stood out less than F1 once the number of angles looked at (about 150 cells) is weighed. These were weekday (largest |t| 2.71, falling Saturdays), past 20-day return inside the rising regime (top quintile +89 bps, t 2.44, already held as rising momentum), and falling-agitated falls at two days (t_day 1.55).

## Ideas
- `135-01.g2_rising-market-up-shock-follow` (from F6, F7, F8): In a rising market, the larger the last day's rise against the coin's usual daily swing over the past 20 days, the larger the rise over the next day.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `135-01.g1_choppy-market-fall-rebound` (from F1, F2, F3, F4, F5): In a choppy market, the larger the last day's fall against the coin's usual daily swing over the past 20 days, the larger the rise over the next two days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

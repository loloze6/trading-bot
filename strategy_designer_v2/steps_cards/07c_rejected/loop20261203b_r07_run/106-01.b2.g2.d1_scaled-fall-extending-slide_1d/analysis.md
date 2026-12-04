---
line: 7.c no effect
backtest: 106-01.b2.g2.d1_scaled-fall-extending-slide_1d
idea tested: 106-01.b2.g2.d1_scaled-fall-extending-slide
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4154 USD
---
## Findings
- **F1:** In choppy agitated bars, on down days, the day's fall divided by the standard deviation of the last 20 daily returns grades the excess 2-day return: slope t +2.56 on 127 non-overlapping cases (winsorised t +2.22), with a mean excess of +0.96 %. The backtest's forecast, which is the same fall standardised against its own past 60 values, grades it at only t +1.21 on 58 cases, even though the two correlate at 0.89. The test measured a diluted version of the idea's own scale.
- **F2:** The grading sits in the largest falls. Split into quartiles of the scaled fall, the excess 2-day return is +0.57 %, −1.44 %, +0.55 % and +4.16 % (t +2.34, 32 cases, mean scaled fall 1.22). The Spearman correlation is only 0.149 (p 0.09), so the effect is carried by the deep end.
- **F3:** The 10-day slide condition adds little. At 2 days, the slope t is +2.15 on 56 slide cases against +1.79 on 71 non-slide cases. At 1 day, all down days together grade at t +2.33 on 268 cases (mean excess +1.04 %), against t +2.10 on the 107 slide cases.
- **F4:** The brief's own measure also grades on down days. The lower the close in its 10-day high-to-low range, the larger the 2-day excess rise: slope t −1.70 on 136 cases, winsorised t −2.03, Spearman −0.177 (p 0.039). By quartile of range position, the lowest returns +2.82 % and the highest −0.38 %. At 5 days the highest quartile returns −5.27 % (t −4.16, 15 cases).
- **F5:** Across all choppy agitated days, the day's own return is followed by a move the other way. The slope of the excess return on the day's return is t −4.21 at 1 day (654 cases) and t −2.56 at 2 days (323 cases). Up days scaled the same way show no grading (t +0.72, 166 cases).
- **F6:** The effect is not stable over time or across coins. The 2-day grading is t +0.47 in w1–w13 (48 cases, mean excess −0.16 %) against t +2.86 in w14–w18 (79 cases, +1.65 %). By year it is t +0.39 in 2017, +1.10 in 2020 and +2.50 in 2021. Only LTC (t +1.54, 47 cases) and ZEC (t +1.76, 34 cases) have enough cases to read on their own.

## Ideas
- `106-01.b2.g2.d1.c1_scaled-down-day-two-day-rebound` (from F1, F2, F3, F6): In a choppy, agitated market, on a down day, the larger the day's fall relative to the coin's usual daily move over the past 20 days, the larger the rise over the next 2 days.
- `106-01.b2.g2.d1.c2_scaled-down-day-next-day-rebound` (from F3, F5): In a choppy, agitated market, on a down day, the larger the day's fall relative to the coin's usual daily move over the past 20 days, the larger the rise over the next day.
- `106-01.b2.g2.d1.c3_down-day-range-floor-rebound` (from F4, F5): In a choppy, agitated market, on a down day, the lower the close sits in the coin's high-to-low range of the past 10 days, the larger the rise over the next 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

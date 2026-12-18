---
line: 7.b inconclusive
backtest: 138-01.e1_choppy-heavy-volume-fall-size-rebound_1d
idea tested: 138-01.e1_choppy-heavy-volume-fall-size-rebound
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4613 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but falls short of the bar: on all the data the slope's t is +1.74 over 375 case-days, while the mean excess of the cases is +1.31 % (t 3.24). In the explore half the cases rebound (mean excess 2-day return +2.48 %, t 3.01, 175 cases on 124 days), but the forecast barely grades them (slope 0.00005, t 0.03).
- **F2:** The rebound does not rise steadily with the forecast. By forecast quartile the mean excess 2-day return is +2.75 % (t 1.54), +1.55 % (t 1.17), +0.69 % (t 0.73) and +4.88 % (t 3.04), so only the top quarter stands out.
- **F3:** The fall measured in usual moves grades the cases better than the plan's forecast, which is standardised against its own past 60 values. On the same cases the slope on the raw fall in 20-day standard deviations has t 1.30 (148 cases, 104 days), against t 0.03 for the forecast.
- **F4:** On every choppy down day of the 2-day grid (474 cases, 298 days), the fall's size (t 1.94) and the volume ratio (t 1.50) each push the 2-day excess return up. Their product has t -1.08, so the two add rather than compound.
- **F5:** Among choppy down days, large falls on heavy volume rebound +4.04 % over 2 days (t 3.10, 52 cases), against +0.92 % for large falls on ordinary volume (t 0.76). Mid falls on heavy volume give +2.48 % (t 0.65), small falls on heavy volume +0.23 %, and small falls on ordinary volume -0.57 %.
- **F6:** Heavy-volume falls rebound most in a choppy market, +3.07 % over 2 days (t 2.27, 85 cases), against +1.10 % in falling (t 1.10) and +1.72 % in rising (t 1.68). The slope on the fall's size is positive only in choppy (t 0.87, against -0.57 in falling and -0.43 in rising).
- **F7:** The rebound is positive on 9 of 10 coins but thin on most of them: XRP +3.49 % (t 2.45, 33 cases), ZEC +3.23 % (t 1.70, 42 cases), LTC +0.85 % (t 0.92, 47 cases). AAVE, GRT and TRX have only 3 cases each, so the slope's t is limited by the number of cases more than by the sign of the effect.

## Ideas
- `138-01.e1.b1_heavy-volume-fall-rebound-more-coins` (from F1, F6, F7): In a choppy market, after a down day traded on heavy volume against its 20-day average, the rise over the next two days grows with the day's fall measured in its 20-day swing. The volume marks the fall as forced; the fall's size alone grades the rebound.
- `138-01.e1.b2_choppy-fall-size-plus-volume` (from F3, F4, F5, F6): In a choppy market, after a down day, the rise over the next two days grows both with the day's fall measured in its 20-day swing and with the day's volume against its 20-day average. The rebound is largest after a large fall on heavy volume.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

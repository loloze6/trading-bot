---
line: 7.c no effect
backtest: 098-03_scaled-rise-two-day-giveback_1d
idea tested: 098-03_scaled-rise-two-day-giveback
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5846 USD
---
## Findings
- **F1:** The tested scaled rise does not predict a give-back. The plan's slope t was -0.46 over 425 cases. Across quintiles of the day's scaled rise, on the rising calm 2-day grid, the 2-day excess return is not monotone: from the lowest quintile up it reads +1.62 % (t 1.99), -0.03 %, +1.07 %, -0.95 %, and -0.29 % for the largest rises (t -0.47, 79 cases). The regression slope on the scaled rise is -0.0042 with t -1.86 (396 cases, 233 days), and that pull comes from rebounds after falls, not from give-backs after big rises.
- **F2:** Where the day closes inside its range carries the effect the brief describes. The slope of the 2-day excess return on close location is -0.0372, t -2.87 (396 cases, 233 days). Closes in the top fifth of the range (0.86 to 1.00) are followed by -1.00 % (t -1.96, 79 cases). Closes in the bottom fifth (0.00 to 0.34) are followed by +1.95 % (t 2.53).
- **F3:** The close-location gradient points the same way in every year and most coins. The yearly slopes are 2016 -0.024 (t -1.48), 2019 -0.005, 2020 -0.036 (t -1.94) and 2021 -0.057 (t -2.22). By coin, ZEC is -0.20 (t -3.85, n 28), BTC -0.026 (t -2.05, n 157) and ETH -0.028 (t -1.51, n 138). XMR is the exception at +0.003 (t 0.17, n 44).
- **F4:** The effect is short-lived, as the brief says. The close-location slope has t -0.76 at 1 day, -2.85 at 2 days and -2.24 at 3 days, then turns positive at 5 days (+0.015, t 0.47). The scaled-rise slope also flips by 5 days (+0.0097, t 1.51).
- **F5:** A short upper shadow, meaning a close at the day's high, is followed by a give-back. The slope of the 2-day excess return on the upper shadow (scaled by the 30-day mean absolute move) is +0.0206, t 2.55 (396 cases). The smallest-shadow quintile is followed by -0.88 % (t -1.50) and the largest by +2.04 % (t 2.80). The shadow's correlation with close location is -0.30, so the two measures overlap only partly.
- **F6:** As the brief warned, the gradient leans on its low end. Among up days the close-location slope holds (-0.049, t -2.23, 221 cases), but among closes at or above mid-range it is weaker (-0.025, t -1.16, 250 cases). Combining the two into close location times positive scaled rise gives t -1.94, no better than close location alone.
- **F7:** The regime's own drift is against shorts. Rising calm bars rose +0.72 % on average over 2 days, and the tested idea's total move was -0.05 % per case against a 0.30 % trade cost. A short only pays where the excess fall, about -1.0 % on the highest closes (F2), clears both the drift and the cost.

## Ideas
- `098-03.c1_calm-uptrend-high-close-giveback` (from F2, F3, F4, F6, F7): In a rising, calm market, the nearer a day's close sits to its high within the day's range, the larger the coin's fall over the next two days.
- `098-03.c2_no-shadow-close-two-day-fade` (from F5, F4, F7): In a rising, calm market, the shorter a day's upper shadow against the coin's usual daily move over the past 30 days, the larger the coin's fall over the next two days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

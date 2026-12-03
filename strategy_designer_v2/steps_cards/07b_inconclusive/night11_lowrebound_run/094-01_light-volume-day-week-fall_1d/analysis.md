---
line: 7.b inconclusive
backtest: 094-01_light-volume-day-week-fall_1d
idea tested: 094-01_light-volume-day-week-fall
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4933 USD
---
## Findings
- **F1:** The fall is concentrated in the lightest days. On the explore half's 7-day grid, the lightest fifth of days by log volume ratio to the prior 30-day mean (ratio below about -0.79, so under about 46 % of the usual volume; median -1.17) is followed by a 7-day excess return of -4.8 % (t -2.90, 149 cases on 80 days). The other four fifths range from -1.2 % to +2.5 % with |t| under 0.9.
- **F2:** The fall grows with lightness only at the light end. The three lightest deciles give -6.2 % (t -2.83), -3.4 % (t -1.94) and -3.3 % (t -1.74). Deciles 4 to 10 swing between -4.2 % and +8.3 % with no order. Inside the light half the correlation of lightness with the 7-day excess return is only 0.097.
- **F3:** Mildly light days dilute the plan's supporting check. Over all light-day cases (forecast below 0) the mean 7-day excess return is -0.16 % (t -0.10, 743 cases on 179 days). The strongest third of forecasts gives -4.8 % (t -2.93), the middle third -0.1 % and the weakest third +3.6 % (t 0.93). This mix is why step 5's slope is significant (t 2.19) but its mean fall is not (t -0.96).
- **F4:** The fall in the lightest fifth builds over the week and lasts beyond it. It is -1.3 % over 3 days (t -0.78), -4.8 % over 7 days (t -2.90) and -6.1 % over 14 days (t -2.44, 142 cases).
- **F5:** The fall does not depend on the day's direction or on a falling trend, as the brief requires. In the lightest fifth, up days are followed by -4.7 % (t -2.36, 69 cases) and down days by -4.8 % (t -1.94, 80 cases). Falling trends give -3.7 % (t -1.09, 43 cases), choppy -9.9 % (t -2.52, 13 cases) and rising -1.0 % (t -0.40, 29 cases).
- **F6:** The fall in the lightest fifth is broad but uneven across coins and years.

## Ideas
- `094-01.b1_very-thin-day-week-fall` (from F1, F2, F3, F5): A day on which a coin trades only a fraction of its average daily volume over the past 30 days is followed by a fall over the next 7 days, and the further the day's volume falls below half of that average, the larger the fall.
- `094-01.b2_thin-day-two-week-fall` (from F1, F4, F5): The lighter a day's volume against the coin's average daily volume over the past 30 days, the larger the fall over the next 14 days, for the days on which the coin trades less than half of that average.
- `094-01.b3_light-volume-more-coins` (from F3, F6): The lighter a day's volume against the coin's average daily volume over the past 30 days, the larger the fall over the next 7 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

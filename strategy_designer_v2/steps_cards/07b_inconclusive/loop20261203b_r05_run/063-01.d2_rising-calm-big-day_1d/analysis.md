---
line: 7.b inconclusive
backtest: 063-01.d2_rising-calm-big-day_1d
idea tested: 063-01.d2_rising-calm-big-day
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3447 USD
---
## Findings
- **F1:** Step 5's measure is on the side the idea predicts but short of the bar: the slope of the excess 5-day return on the forecast is +0.00166 with a day-clustered t of 1.25 (301 cases on 166 days), and the forecast-weighted mean excess return is +1.50 %, so only the t is missing.
- **F2:** The idea's size is small and unsure. Its unusual move is +0.41 % per case over 5 days (t 0.72, 366 days), a strength of 0.014 of the coin's usual 10.58 % move. That is 1.4 times the 0.29 % cost of a trade, against a total move of +1.27 %, which is 4.5 times the cost.
- **F3:** The effect points the same way wherever there are enough cases to read it.
- **F4:** Within rising calm, the swing-scaled day's move does carry on, and the signal is in the largest rises.
- **F5:** The forecast quartiles are not graded in the middle: excess 5-day returns are +1.4 %, −0.5 %, −2.1 % and +7.2 % from lowest to highest. The test's linear slope is therefore diluted by mid-sized cases on few observations.
- **F6:** The cases are concentrated on few coins.

## Ideas
- `063-01.d2.b1_rising-calm-big-day-more-coins` (from F1, F2, F3, F4, F6): In a rising, calm market, the larger a coin's one-day rise against its usual daily swing (the standard deviation of its daily returns over the past 30 days), the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

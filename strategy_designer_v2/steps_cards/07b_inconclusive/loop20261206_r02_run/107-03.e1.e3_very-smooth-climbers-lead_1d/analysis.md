---
line: 7.b inconclusive
backtest: 107-03.e1.e3_very-smooth-climbers-lead_1d
idea tested: 107-03.e1.e3_very-smooth-climbers-lead
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.3961 USD
---
## Findings
- **F1:** The test's result is on the side the idea predicts but short of the bar: the pooled slope of the 5-day excess return on the forecast is +0.0017 with a day-clustered t of 1.76 (375 grid cases, 207 days), and the top-fifth check passes (+2.6 %). In the explore half, the positive-forecast cases beat holding by +2.06 % over 5 days (t 1.90, 198 cases).
- **F2:** The effect is graded and sits in the strongest cases. On positive-forecast cases in rising calm, the top forecast bin (n 80, mean forecast 19.7, smoothness ratio 1.90) has a mean 5-day excess of +4.36 % and a 10-day excess of +8.45 %. The lower three bins (n 38–40, ratio 0.16–0.99) earn only +0.43 % to +0.58 % over 5 days and −1.1 % to +1.2 % over 10 days.
- **F3:** The direction holds at every horizon. The slope's t on the forecast is +1.59, +2.52, +1.89, +2.79 and +2.41 at 1, 3, 5, 10 and 20 days. Across all rising calm grid cases, the t on the smoothness ratio is +3.12 at 5 days and +3.50 at 10 days. The plan's 5-day horizon is not where the effect is weakest.
- **F4:** The test is thin because rising calm is rare and only 8 of the 12 planned coins ran. There are 292 rising calm grid cases in the explore half, and the days of the regime are 11 % of the coins' days. BTC and ETH give 134 of the 198 positive cases. ALGO (6), DOGE (4), BCH (8) and LTC (14) are too few to show anything.
- **F5:** The slope is positive in most coins and years where it can be read: BTC t +1.38, ETH +1.03, XRP +1.49, LTC +0.94, with ZEC the exception at −1.01. By year it is +1.26 in 2016, +2.50 in 2020 and +0.60 in 2021, against −0.52 in 2017 and −0.75 in 2019. That looks like a small effect blurred by too few cases, not an effect confined to one part of the data.
- **F6:** The brief's own measure, the share of up days, adds nothing once the size of the rise is fixed. In rising calm, the 20-day up-share has t +0.18 at 5 days and −0.74 at 20 days once the 20-day return is in the regression, while the 20-day return has t +1.77 and +2.07. Up-share quintiles are not monotonic (5-day excess +1.6 %, −1.8 %, +2.6 %, −0.9 %, +7.3 %). The volatility-scaled smoothness ratio, not the count of up days, is the measure to keep.

## Ideas
- `107-03.e1.e3.b1_smooth-climbers-more-coins` (from F1, F2, F3, F4, F5): In a rising, calm market, the smoother a coin's 20-day rise against its daily swings, the more it rises over the next 5 days. The rise grows fastest in the coins whose rise is several times their usual 20-day swing.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

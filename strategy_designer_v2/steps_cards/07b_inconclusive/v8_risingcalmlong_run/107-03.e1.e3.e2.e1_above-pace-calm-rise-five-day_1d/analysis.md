---
line: 7.b inconclusive
backtest: 107-03.e1.e3.e2.e1_above-pace-calm-rise-five-day_1d
idea tested: 107-03.e1.e3.e2.e1_above-pace-calm-rise-five-day
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.3838 USD
---
## Findings
- **F1:** Step 5's main measure is on the side the idea predicts but short of the bar: the slope is +0.00093 with a day-clustered t of 1.00 on 616 rising-calm grid cases (385 with a forecast above 0, over 208 days), and the size is +0.97 % unusual move per case over 5 days (t 1.12, 247 days, strength 0.079), so the effect is about as large as real ideas measured so far but too uncertain for this sample.
- **F2:** The forecast's slope on the coin's excess return is positive at every horizon in the explore half, with t falling as the grid thins: 1 day t 1.83 (1,264 cases), 3 days t 1.78 (414), 5 days t 1.28 (246), 10 days t 1.13 (121), 20 days t 0.51 (60); the result is limited by the number of cases, not by the effect changing sign.
- **F3:** The effect is not confined to one part of the data that could be isolated: by coin the 5-day slope is positive on BTC (t 0.68, 90 cases), ETH (t 0.80, 84) and XRP (t 1.18, 27) and negative only on ZEC (t -0.63, 21); by year it is positive in 2016, 2020 and 2021 (t 0.56, 0.97, 0.55) and slightly negative in 2019 (t -0.33, 52 cases); and rising calm covers only 15 % of the grid cases, so every subset is thin.
- **F4:** Grouped by forecast, the 5-day excess return is -1.54 % at a forecast of 0 (64 cases) against +1.56 %, +4.38 %, +1.15 % and +2.87 % in the bins (0,5], (5,10], (10,15] and (15,20] (69, 41, 22 and 50 cases); the sign is on the idea's side, but within the positive forecasts the effect is not clearly graded.
- **F5:** The brief's steadiness reading adds nothing once the size of the 20-day rise is held fixed: the share of up days, taken net of its fit on the 20-day return, has a slope t of 0.14 at 5 days (201 cases), 0.19 at 10 days and 0.00 at 20 days; whatever effect there is comes from the rise against its own usual pace, which is the tested idea.

## Ideas
- `107-03.e1.e3.e2.e1.b1_above-pace-calm-rise-more-coins` (from F1, F2, F3): In a rising, calm market, the higher a coin's 20-day rise stands against its own past year's 20-day rises, the more it rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

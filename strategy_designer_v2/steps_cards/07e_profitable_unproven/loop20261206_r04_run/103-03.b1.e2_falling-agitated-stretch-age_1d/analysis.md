---
line: 7.e profitable but not proven
backtest: 103-03.b1.e2_falling-agitated-stretch-age_1d
idea tested: 103-03.b1.e2_falling-agitated-stretch-age
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4346 USD
---
## Findings
- **F1:** The test measured the forecast, and the forecast does not carry the age of the stretch. After its standardising it sits at its cap almost from the start of a stretch: its mean is 18.8 at ages 0 to 10 days and exactly 20.0 at every older age. So the plan's slope of the 10-day excess return on the forecast was flat (t 0.41 over 178 cases). The same grid regressed on the raw age of the stretch gives a positive slope at every horizon: 10 days slope +0.43 % per day of age (t 2.39, n 39), 5 days +0.19 % (t 2.59, n 79), 3 days +0.10 % (t 2.60, n 135), 20 days +0.68 % (t 1.59, n 19).
- **F2:** Inside the falling agitated regime, the coin's daily return above its normal drift rises steadily with the stretch's age. It is -48.8 bps at ages 0 to 10 days (t by day -0.99, 85 days), -12.1 bps at 10 to 20, +41.3 bps at 20 to 30, +77.0 bps at 30 to 40, and +177.2 bps at 40 to 60 (t by day 2.37, 36 days). The daily slope on age is +0.045 % per day (t 3.18, 406 coin-days).
- **F3:** Age grades the rebound, not depth or the time since the last low. Taken alone on the daily excess, the days since the 60-day low give t 0.42, the fall from the 60-day high t 1.51, the 20-day return t 0.31 and the 5-day return t -0.89. Together with age in one regression, age keeps t 2.26, while the days since the low fall to -0.14 and the depth to -0.20.
- **F4:** Much of the book is the coin's own rise during these stretches. On the regime's days the book earns 36.8 bps a day (Sharpe 2.63) against 49.1 bps for holding (Sharpe 2.35). Of the book's 36.8 bps, 17.6 bps is the market's rise and 19.2 bps is timing, and the book's day returns correlate 0.98 with holding's. The timing part is the age effect: the gain is 0.06 over 204 coin-days aged 0 to 20 days, against 1.67 over 201 coin-days aged 20 days or more.
- **F5:** The evidence is thin and concentrated. There are 11 stretches on 4 coins in the explore half (BTC 168 coin-days, LTC 172, ZEC 47, XRP 19), and window w17 carries 0.95 of the 1.78 summed gain. The top 10 days give 0.73 of the 0.82 summed daily book returns.
- **F6:** Even so, the age gradient repeats where stretches are long enough to show it. At ages 40 to 60 days the daily excess is +271 bps in w10 and +164 bps in w17, while at ages 0 to 10 days it is -181 bps in w10, -133 bps in w14 and -92 bps in w17. By coin, the 40 to 60 day excess is +152 (BTC), +164 (LTC) and +300 bps (ZEC).
- **F7:** The effect is large against the cost of a trade, 0.29 % per buy and sell. At ages 30 to 60 days the daily excess of 77 to 177 bps alone covers the cost several times over within a 5-day hold. The negative size in the plan (-0.50 % over 10 days) came from cases dominated by young stretches, which the forecast weighted almost as fully as old ones.

## Ideas
- `103-03.b1.e2.e1_raw-stretch-age-five-days` (from F1, F2, F3, F6, F7): In a falling, agitated market, the coin's rise over the next 5 days grows steadily with the number of days it has already spent in its current falling, agitated stretch. In the stretch's first weeks the coin trails its normal drift, and every further day of age adds to the rebound that follows, with no ceiling on that grading.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

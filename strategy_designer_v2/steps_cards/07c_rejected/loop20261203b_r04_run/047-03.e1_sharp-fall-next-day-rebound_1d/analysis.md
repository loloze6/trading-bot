---
line: 7.c no effect
backtest: 047-03.e1_sharp-fall-next-day-rebound_1d
idea tested: 047-03.e1_sharp-fall-next-day-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3951 USD
---
## Findings
- **F1:** In falling agitated bars, a fall of at least half the 30-day mean daily range is followed by a rebound that grows with the horizon, on non-overlapping grids with the t taken by day: excess over the coin's drift is +2.07 % at 1 day (t 2.18, 47 cases, 29 days), +4.62 % at 2 days (t 2.62, 21 cases, 13 days) and +11.85 % at 3 days (t 3.69, but only 10 cases on 7 days).
- **F2:** The grading the idea claims is real but weak at the plan's 1-day horizon and strong at 3 days: on falling agitated down days, the slope of excess return on the fall in ranges is 0.023 at 1 day (r 0.14, p 0.075), 0.068 at 2 days (r 0.31, p 0.008) and 0.151 at 3 days (r 0.54, p 0.0002).
- **F3:** The plan's forecast did not pick out the largest falls. Its standardisation over 60 days made the forecast ≥10 bars ordinary falls: the median fall was 0.56 range, the largest 1.55, and the mean was -0.59. Their 1-day excess was +1.43 % (t 1.72, 38 days), against -0.03 % on flat-forecast bars (219 cases). Falls of 1 range or more happened only twice in the regime, so the cubic "largest falls" tail the test leaned on barely exists.
- **F4:** The rebound after falls of at least 0.5 range points the same way on every coin at 1 day: BCH +2.81 %, LTC +1.60 %, XMR +3.52 %, XRP +1.61 %, ZEC +3.11 %. It is positive in 2019 (+0.52 %, 4 cases), 2020 (+2.08 %, t 2.16) and 2021 (+2.36 %, t 1.22), and in each window seen at 2 days (w13 +3.08 %, w14 +1.63 %, w17 +5.27 %).
- **F5:** Measured against the 30-day standard deviation of daily returns, the rebound is graded at 1 day. A day down 1 to 2 standard deviations is followed by +2.56 % excess (t 2.40, 16 days), down 0.5 to 1 by +1.36 % (t 1.35), and down 0 to 0.5 by +0.56 % (t 0.74). An up day of 0 to 0.5 is followed by -0.02 %.
- **F6:** The size of the move covers a trade's cost only on the clear falls. The total move after a fall of at least 0.5 range is +2.47 % at 1 day and +5.53 % at 2 days, against a cost of 0.33 % per trade. The test's average case, which was mostly small falls, moved +0.22 %, 0.7 times the cost.
- **F7:** The rebound is not unique to the regime. Outside falling agitated, falls of 0.5 to 1 range are also followed by +0.78 % at 1 day (t 2.46, 437 cases), but that is smaller than the +2.07 % inside the regime (F1).

## Ideas
- `047-03.e1.c1_ranged-fall-three-day-rebound` (from F1, F2, F4, F6): In a falling, agitated market, a down day is followed by a rise over the next three days, and the rise grows with the size of the day's fall measured in units of its 30-day average daily range.
- `047-03.e1.c2_volatility-scaled-fall-two-day-rebound` (from F5, F1, F3, F6): In a falling, agitated market, a down day is followed by a rise over the next two days, and the rise grows with the day's fall measured in units of the standard deviation of the coin's daily returns over the past 30 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 101-01.b2_deep-slip-ten-day-decline_1d
idea tested: 101-01.b2_deep-slip-ten-day-decline
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4196 USD
---
## Findings
- **F1:** In the explore half, the rising calm cases on the 10-day grid (141 cases) had a mean short-side unusual move of -0.85 % and a mean short-side total move of -3.88 %, and the quartile nearest the 20-day high had -7.8 % (29 cases): a short loses on average in this regime, worst of all on coins still at their high.
- **F2:** Measuring the slip from the highest close of the past 40 days instead of 20 (in 30-day usual daily moves), deeper slips were followed by larger short-side unusual moves at every horizon tested: at 20 days the slope was -0.049 with t -3.25 (56 cases, 31 days), at 10 days t -2.77 (115 cases, 64 days) and at 5 days t -2.85 (233 cases, 132 days).
- **F3:** The 40-day slip at 20 days held in both parts of the explore half: t -2.68 on w1–w13 and t -2.81 on w14–w18. The tested 20-day slip at 10 days weakened from t -2.40 on w1–w13 to t -1.36 on w14–w18.
- **F4:** The tested 20-day slip graded the 10-day short-side unusual move in the explore half (slope t -2.36, 115 cases, 64 days), but not in order: deepest quartile +5.8 %, then -2.6 %, -1.0 % and -7.8 % for the nearest quartile. On all windows, step 5 read t -0.64 (313 cases), so the check half does not carry the 20-day version.
- **F5:** For the 20-day slip at 10 days, the slope pointed the same way on each of the four coins with at least 8 case-days, though none was decisive alone: BTC t -1.60 (37), ETH t -1.61 (35), XMR t -1.46 (15), XRP t -1.67 (9).
- **F6:** Several other angles showed nothing that stood out from chance:
- **F7:** The book lost: Sharpe -1.30 and yearly return -66.5 %. Per case the total move was -2.40 % against a cost of 0.29 % per trade. Even the deepest third's +2.2 % unusual move barely covers the -1.68 % drift against the short plus the cost.

## Ideas
- `101-01.b2.g1_forty-day-high-slip-decline` (from F2, F3, F5, F1, F7): In a rising, calm market, the further a coin's close has slipped below its highest close of the past 40 days, measured in its 30-day usual daily moves, the larger its fall over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

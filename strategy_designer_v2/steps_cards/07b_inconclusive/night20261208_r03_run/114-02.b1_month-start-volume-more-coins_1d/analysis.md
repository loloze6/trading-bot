---
line: 7.b inconclusive
backtest: 114-02.b1_month-start-volume-more-coins_1d
idea tested: 114-02.b1_month-start-volume-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4136 USD
---
## Findings
- **F1:** The test's own result is on the predicted side but short of the bar: slope +0.00227 with day-clustered t 1.52 on 924 coin-cases and 124 dates, top-minus-bottom third +1.68 %. The size is 0.028 of a usual move with t 0.74 over 116 days, and the total move of +0.30 % is 0.9 times the 0.34 % cost of a trade. The test already used all 19 coins and all four folds, so no more data is available.
- **F2:** At the plan's own 2-day horizon, the grading by volume is absent in the explore half: the slope of excess return on log same-weekday volume ratio has t 0.24 (204 cases), top-minus-bottom is -0.28 %, and the five volume quintiles do not climb (excess +0.76 %, +1.69 %, +1.85 %, +0.38 %, +1.44 % from lightest to heaviest).
- **F3:** The volume grade shows over a longer horizon than the plan's. From the first day's close it reads t 1.43 with top-minus-bottom +2.6 % over 5 days, against t -1.55 over 1 day. From the last day of the month's close, the 4-day excess return rises with that day's volume ratio (slope 0.020, t 2.12, 204 cases).
- **F4:** The volume claim of the brief does not hold. The median same-weekday volume ratio on turn days (last day to the 3rd) is 0.67, against 0.74 on other days, and the ratio falls from 0.82 three days before month end to 0.64 on the 5th.
- **F5:** Turn-of-month days earn more than other days, but not clearly. Taken per date, the mean excess daily return is +0.46 % on 323 turn dates against +0.00 % on 1,730 other dates (Welch t 1.48). The difference is positive in 65 % of 17 windows and negative in 2016 and 2017, so it drowns in the coins' daily swings of about 5 to 7 %.
- **F6:** The grading is not concentrated in one regime or coin. By trend the slopes have t 0.01 to 0.27, by agitation t -0.98 to 0.61, and only TRX shows t 2.67, on 12 cases.

## Ideas
- `114-02.b1.b1_heavy-month-end-volume-4-day-rise` (from F3, F1, F2): At the close of the last day of a calendar month, the more that day's volume exceeds the coin's usual volume for the same weekday over the past 12 weeks, the more the coin's price rises over the next 4 days.
- `114-02.b1.b2_heavy-month-start-volume-5-day-hold` (from F3, F1, F2): At the close of the first day of a calendar month, the more that day's volume exceeds the coin's usual volume for the same weekday over the past 12 weeks, the more the coin's price rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

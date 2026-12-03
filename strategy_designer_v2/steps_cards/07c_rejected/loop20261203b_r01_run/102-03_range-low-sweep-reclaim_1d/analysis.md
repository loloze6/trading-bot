---
line: 7.c no effect
backtest: 102-03_range-low-sweep-reclaim_1d
idea tested: 102-03_range-low-sweep-reclaim
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 3.6800 USD
---
## Findings
- **F1:** In choppy agitated markets, how low a day closes within its own range predicts the next day, but the opposite way from the brief: days in the lowest fifth of close location (close nearest the low) are followed by a next-day excess return of +1.66 % (t 2.58, 151 cases on 110 days), while the highest fifth (close nearest the high) is followed by -1.32 % (t -2.67, 155 cases on 118 days); the slope of the next-day excess return on close location is -0.0283 (t -2.99, n 679).
- **F2:** In the same regime, the size of the day's fall against the past 20 days' mean daily range predicts the next day's rise: the slope of the next-day excess return on that fall is 0.0100 (t 2.95, n 679), and the largest-fall fifth (a fall above about 0.42 mean ranges) is followed by +2.07 % (t 2.69, 134 cases on 99 days).
- **F3:** The rebound is a one-day effect that fades over the plan's horizon: the slope on the fall goes from t 2.95 at 1 day to 1.41 at 2 days, 0.88 at 3 days and 0.30 at 5 days, and the lowest close-location fifth goes from t 2.58 at 1 day to 1.88 at 3 days.
- **F4:** The tested event barely occurs and does not rise: in the regime, sweep-and-reclaim days give 26 one-day cases with a mean excess of +0.06 % (t 0.02) and 7 three-day cases with -1.57 % (t -0.38). Sweeps that close back below the prior low give +4.80 % next day (t 2.11, 20 cases on 15 days). Outside the regime, sweep-and-reclaim is negative (-2.02 % over 3 days, t -1.49, 65 cases).
- **F5:** The lower shadow itself carries no rise: the top third of shadows against the mean range is followed by +0.03 % over 1 day (t 0.05) and -0.07 % over 3 days (t -0.06). The slope of the 3-day excess on shadow length is negative (-0.0577, t -1.91, n 225). Long shadows that close high (close location above 0.6) are followed by -0.86 % next day (t -1.23).
- **F6:** The fall-rebound is specific to the regime and broad across coins. Outside choppy agitated, the slope on the day's fall is only 0.0023 (t 2.66, n 5771), against 0.0100 inside it. Inside it, down days are followed by a positive next-day excess on 5 of 6 coins (BTC +1.55 %, ETH +1.40 %, LTC +0.83 %, XMR +2.28 %, ZEC +1.25 %; XRP -0.88 %) and in every year 2017 to 2021 (+0.83 % to +2.34 %).

## Ideas
- `102-03.c1_low-close-next-day-rebound` (from F1, F3, F4, F5): In a choppy, agitated market, a day with a sharp intraday fall that closes near its low is followed by a rise over the next 1 day. The rise is larger the lower the close sits within the day's range.
- `102-03.c2_range-scaled-fall-next-day-rebound` (from F2, F3, F6): In a choppy, agitated market, a day that falls sharply is followed by a rise over the next 1 day. The rise is larger the bigger the day's fall against the coin's average daily range over the past 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

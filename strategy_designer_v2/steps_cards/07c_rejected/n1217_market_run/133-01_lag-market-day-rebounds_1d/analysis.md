---
line: 7.c no effect
backtest: 133-01_lag-market-day-rebounds_1d
idea tested: 133-01_lag-market-day-rebounds
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5560 USD
---
## Findings
- **F1:** At the plan's 3-day horizon, how far a coin fell behind the market says nothing about its next 3 days: across all 2986 non-overlapping cases on 733 days, the slope of the excess 3-day return on the gap is 0.093 with a day-clustered t of 0.87; the lagging cases average −0.055 % against the coin's mean; the 10 % largest lags average −0.65 % (t −0.74); step 5's own reading gives slope t 0.77 and an unusual move of +0.00 % (t 0.02, 0.002 of a usual move).
- **F2:** No other horizon shows the reversal either: the day-clustered t of the excess return on the gap is 0.95, −0.68, 0.87, 0.25 and 0.88 at 1, 2, 3, 5 and 10 days; the gap standardised over 60 days gives t 1.35, −0.58, 0.75, 0.63 and 0.37.
- **F3:** Only on the next single day, and split by side, does the gap carry anything, and it is a V shape, not a reversal: on the lagging side the larger the lag, the higher the next day (slope −0.171, t −2.29, about 5,177 cases); on the leading side the larger the lead, the higher the next day too (slope +0.117, t 2.08), which is continuation, not give-back. The 10 % largest lags gain only +0.23 % the next day (t 0.68), against a trade cost of 0.34 %, and the lag-side effect is gone after 2 days (t −1.03) and 3 days (t 0.12).
- **F4:** The market's shared part did the opposite of the brief: a coin's next-day excess return falls with the market's own move that day (slope −0.129, day-clustered t −3.05 over 9,223 cases on 2,155 days). This holds in choppy markets (t −2.84), rising markets (t −2.39), 2020 (t −3.21) and 2021 (t −2.18). It is gone by 3 days (t 0.11).
- **F5:** No regime or year holds the 3-day effect: falling markets give the best slope (0.34) but a clustered t of only 1.47; agitated gives t 0.71 and calm t 1.24; the years point both ways (2016 t −0.86, 2019 t −0.58, 2018 t 1.42).
- **F6:** The book earned the coins' drift, not the idea: its Sharpe of 0.67 is 0.113 below holding's. Per case, the total move of +0.40 % is entirely the normal drift, 1.2 times the 0.34 % trade cost, while the unusual move is 0.0 times the cost.

## Ideas
- `133-01.c1_lag-rebounds-next-day` (from F3, F2, F1): When a coin's one-day return falls short of the crypto market's average one-day move, the coin rises over the next day, and the further it fell behind the market that day, the larger the rise.
- `133-01.c2_market-day-gives-back` (from F4, F2): After a day on which the crypto market as a whole rose, a coin falls over the next day, and after a day on which the market fell, the coin rises over the next day; the larger the market's one-day move, the larger the coin's move back.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

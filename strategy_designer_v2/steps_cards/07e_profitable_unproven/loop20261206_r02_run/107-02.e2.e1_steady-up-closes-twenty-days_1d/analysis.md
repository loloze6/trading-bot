---
line: 7.e profitable but not proven
backtest: 107-02.e2.e1_steady-up-closes-twenty-days_1d
idea tested: 107-02.e2.e1_steady-up-closes-twenty-days
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.6070 USD
---
## Findings
- **F1:** Half the book's gain is the market's own rise. On the 842 days of the rising-calm regime the book earns 58.3 bps a day; 29.9 bps of that is the position times the coins' mean daily return. The other 28.7 bps is timing, with t 2.15 by day. The mean position is 0.87 of the book, so the book is mostly long a coin that is already rising.
- **F2:** Two coins carry almost the whole gain. BTC (459 regime days, gross sum +2.66) and ETH (435 days, +3.10) make up about 97 % of the gross sum of +5.93. ETH alone gives +1.65 of the +1.97 timing sum. BCH, DOGE and LTC lose (timing −0.29, −0.18, −0.53).
- **F3:** The gain sits in a few periods, and the latest one loses. By year, 2016, 2017 and 2020 give +1.69, +1.61 and +2.34 of gross sum. 2021 loses −0.40, with timing −0.96, almost all of it in window w18 (−0.56 gross, −1.11 timing). The 10 best days hold 39 % of the gross sum.
- **F4:** The tested share of up closes adds nothing once the size of the past rise is the same.
- **F5:** The book is long more often after a past rise, not on days that pay better. Its regime days in a position have a mean 10-day return of +5.9 % against −3.7 % when flat. Their next-day return is no better: 34.4 bps against 36.3 bps.
- **F6:** The past rise orders the outcomes in the regime.
- **F7:** How straight the climb was predicts the next move at every horizon, with t about 2. Straightness here is the 10-day net return over the sum of the 10 absolute daily moves. Its t is 2.31 over 5 days (251 cases), 2.01 over 10 days (124 cases) and 2.05 over 20 days (54 cases). This is the one form of steadiness the data supports, but it was not separated from the size of the rise, and it is close to the held book 107-03.e2 ("straight climb continues").
- **F8:** The move per case is large against the cost. The total move is +6.45 % per 20-day case, 20 times the 0.32 % cost of a trade. The unusual move of +2.82 % has t 0.83 over 116 days. So the cost is not what limits the book: the uncertainty about the timing gain is.

## Ideas
- `107-02.e2.e1.e1_calm-rise-path-efficiency` (from F4, F7, F6): In a rising, calm market, the straighter a coin's climb over its last 10 days (its 10-day net return as a share of the sum of its 10 absolute daily moves), the more the coin rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

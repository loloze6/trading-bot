---
line: 7.e profitable but not proven
backtest: 107-03.e1.e3.e2.e1_above-pace-calm-rise-five-day_1d
idea tested: 107-03.e1.e3.e2.e1_above-pace-calm-rise-five-day
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4538 USD
---
## Findings
- **F1:** Over its 1264 rising-calm coin-days, the book earned a mean of 0.370 % a day per coin-day, against 0.499 % for holding the coin. Of the book's 0.370 %, 0.154 % comes from the market's own rise (the position held times the coin's mean daily return) and 0.217 % from timing. The timing t is 2.09, but it counts coin-days rather than days, so it overstates how sure the timing is.
- **F2:** The gain sits on a few days and two coins. The 10 best coin-days sum to 2.24 of the book's 4.68 total, and the 30 best to 4.59, while the 10 worst sum to -1.48. Of the 366 trades, the mean net is +10.2 % but the median is +1.26 %, and the 10 best trades hold 1282 of the 3717 points. BTC (1.72) and ETH (1.62) carry 71 % of the total, and the year 2020 carries 1.93 of it.
- **F3:** What the book mostly captures is being in only when the 20-day return is positive, not how high that return stands. On the 5-day grid in the regime, cases with a forecast above 0 rose a mean of +4.08 % over 5 days (182 cases), against +0.02 % for forecast 0 (64 cases). Yet the forecast's grade barely ranks the excess return: rank correlation 0.044 at 5 days (p 0.49, 246 cases) and 0.129 at 10 days (p 0.16, 121 cases).
- **F4:** The brief's own measure, the share of up days over 20 days, does not rank the following excess return in the regime. Its rank correlation is -0.019 at 1 day (1055 cases), -0.017 at 5 days (201 cases) and 0.048 at 10 days (98 cases).
- **F5:** A coin's mean absolute daily return over the last 20 days ranks the next excess return the other way: the smaller the daily swings, the larger the rise, and the gap widens with the horizon.
- **F6:** Path efficiency over 20 days (the 20-day return over the sum of absolute daily returns) leans the same way, though not surely.
- **F7:** Nearness to the 60-day high ranks the excess return most strongly of all the measures tried. At 5 days the rank correlation is 0.311 (p 0.0002, 137 cases), with +6.55 % for the top third against -1.95 % for the bottom third. At 10 days it is 0.418 (p 0.0004), with +12.6 % against -6.0 %. This repeats ideas the map already holds in rising calm long (107-01.e1.e1 "calm rise near recent high", 110-03.e2.e1 "calm rise nearness to high"), so it is not proposed here.

## Ideas
- `107-03.e1.e3.e2.e1.e1_small-steps-rise-continues` (from F5, F6, F4): In a rising, calm market, the smaller a coin's average daily move over its last 20 days, the more it rises over the next 10 days: a rise made of small daily steps keeps going further than one made of large swings.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.e profitable but not proven
backtest: 133-01.e2.e1_quietest-coins-rise-most_1d
idea tested: 133-01.e2.e1_quietest-coins-rise-most
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4598 USD
---
## Findings
- **F1:** On the 744 days of its regime the book earns 39.4 bps a day, against 59.9 bps for holding the same coins. Of the book's gain, 19.5 bps comes from the market's own rise and 19.9 bps from timing (t 2.36). Mean position is 0.65, so the book holds less than the coin and loses to plain holding.
- **F2:** The sizing, not the quietness signal, carries the book. The position runs opposite to the coin's realised volatility (correlation −0.72), so BTC is held at a mean of 1.01 against 0.23 to 0.59 for the other coins. BTC gives 189.2 % of the 374.8 % summed gain, 132.8 % of it from the market's own rise; ETH gives 147.8 %.
- **F3:** The gain sits in a few periods and a few days. 2020 gives 187.6 % of the 374.8 % total, and 2021 loses 23.0 % while holding gains 86.5 % (w18: −33.5 % against +50.2 %). The top 30 of 1120 coin-days give 301.4 %.
- **F4:** The tested signal does not grade next-day moves. By quintile of the position size, the next-day excess over the coin's drift is +44.6, −16.3, −21.8, +61.5 and +21.6 bps. The 20-day quietness slope on the 20-day grid is t −2.59 (43 cases) but only t −0.40 at 5 days (181 cases) and t −1.62 at 10 days (89 cases), against the step-5 verdict's t −0.46 on 135 cases: not robust.
- **F5:** The book earns at a particular age of the coin's calm uptrend. In days 10 to 30 after the coin entered rising calm, the book makes 90.6 bps a day and holding 103.6 bps (324 coin-days). In the first 10 days it makes −2.7 bps (hold 27.7), in days 30 to 60 20.9 bps, and after 60 days 16.5 bps.
- **F6:** The same age pattern holds on non-overlapping grids, against the coin's normal drift. Over the next 5 days the excess is +3.78 % for ages 10 to 30 (t 2.05, 62 cases), against +1.28 % for 0 to 10, +0.69 % for 30 to 60 and −0.98 % after 60. Over the next 10 days it is +8.21 % (t 2.06, 30 cases), against −0.63 %, +1.79 % and −1.19 %. Over the next 20 days it is +10.3 % (t 1.31, 16 cases).
- **F7:** The age pattern appears on 4 of the 5 coins seen in both early bins. The daily excess for days 10 to 30 against days 0 to 10 is: ETH +103.7 against +35.7 bps, BTC +33.5 against −48.7, XRP +59.5 against −114.1, BCH −78.2 against −99.6. Only 22 of 36 regime periods reached day 10, so the evidence is thin.

## Ideas
- `133-01.e2.e1.e1_young-calm-uptrend-continues` (from F5, F6, F7, F1): In a rising calm market, once a coin's calm uptrend has held its first couple of weeks, the younger that calm uptrend still is, the more the coin rises over the next 10 days. Measured from the day the coin entered rising calm, the coin's gain over the next 10 days shrinks as the uptrend ages past its first month.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

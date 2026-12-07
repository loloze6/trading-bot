---
line: 7.e profitable but not proven
backtest: 107-03_unusual-up-day-share-rise_1d
idea tested: 107-03_unusual-up-day-share-rise
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4592 USD
---
## Findings
- **F1:** The book's gain on its regime days is half the coin's own rise and half timing. Over 842 days of rising calm, the book earns 53.5 bps a day (Sharpe 2.78) against 54.5 bps for holding (Sharpe 2.19). Of the 53.5 bps, 26.0 bps comes from the market's own rise and 27.5 bps from timing, with a timing t of 2.18.
- **F2:** The timing comes from being in the coin when it rises and out when it does not. The coin's next-day return is 42.3 bps on the 1135 coin-days in a position and 4.3 bps on the 287 coin-days flat.
- **F3:** Two coins carry the book. BTC holds 51 % of the summed book return (459 coin-days, 57.6 bps a day) and ETH holds 48 % (435 coin-days, 57.0 bps a day). LTC (−32.5 bps), BCH (−29.4 bps), DOGE and ALGO lose. By window, w11, w14, w15, w2, w3 and w6 each give 14 to 21 % of the sum, and w18 loses 7.8 %.
- **F4:** The tested comparison, the up-day share, carries nothing beyond the size of the rise. On the rising calm 10-day grid, the 20-day minus 90-day share has a slope t of 0.84 on only 36 cases. In the same grid with the 20-day return beside it, the 20-day up share has a day-clustered t of 0.19 at 5 days (231 cases, 137 days) and 0.39 at 10 days.
- **F5:** Steadiness measured as the 20-day return over the 20-day daily volatility × √20 does predict the coin's unusual move in rising calm. Its day-clustered t is 2.17 at 5 days (231 cases, 137 days) and 2.25 at 10 days (114 cases, 67 days). With the 20-day return added as a regressor it stays at t 2.28 at 5 days, while the 20-day return turns negative (t −0.73).
- **F6:** The effect is graded across the quartiles of that steadiness measure:
- **F7:** The 5-day steadiness slope does not rest on one coin. Leaving out any one coin, its t stays between 2.62 and 3.30. By year it is uneven: t 1.63 in 2020, 1.09 in 2016, and slightly negative in 2017 (−0.10) and 2019 (−0.37).
- **F8:** Path efficiency, the 20-day net log move over the sum of absolute daily log moves, also predicts the unusual move. Its day-clustered t is 2.51 at 5 days and 2.43 at 10 days, and it is the feature the book's allocation tracks most (correlation 0.48). With the 20-day return added it weakens to t 1.74 at 5 days.

## Ideas
- `107-03.e1_smooth-rise-beats-noise` (from F5, F6, F7, F4, F1): In a rising, calm market, the larger a coin's 20-day return relative to the size of its daily swings over those 20 days, the more the coin rises over the next 5 days.
- `107-03.e2_straight-climb-continues` (from F8, F2, F3): In a rising, calm market, the closer a coin's net move over its last 20 days comes to the sum of its daily moves in absolute size (a straight climb with few reversals), the more the coin rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.e profitable but not proven
backtest: 107-02.e2.e1.e1.e2_straight-climb-week-continuation_1d
idea tested: 107-02.e2.e1.e1.e2_straight-climb-week-continuation
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4438 USD
---
## Findings
- **F1:** Over the 801 explore days in rising calm, the book earned 53.1 bps a day (t 4.12, Sharpe 2.78 against 2.64 for holding the same coin-days); 21.8 bps of that comes from the market's own rise and 31.3 bps from timing.
- **F2:** The timing sits in the straightest half of the forecasts. In rising calm, the coin's next-day return is 108.2 bps when the forecast is at or above its median (402 coin-days), 44.9 bps below the median (423) and 1.2 bps when the book is flat (439). The book earns 137.5 bps, 7.4 bps and −0.3 bps a day in the same three groups.
- **F3:** Raw 10-day straightness predicts more strongly at 10 days than at the plan's 5 days. In climbing coins in rising calm, the day-clustered slope t of the excess return on raw straightness is 2.19 at 5 days (128 cases, 96 days), 2.59 at 10 days (63 cases, 49 days) and 1.43 at 20 days (23 cases). The plan's forecast, standardised against its own past 60 values and squared, gave t 0.64 at 5 days.
- **F4:** Straightness carries the effect, not the size of the rise. With both measures in one regression at 10 days, straightness has t 2.86 and the 10-day return has t −0.87; alone, the 10-day return has t 0.85, and the two correlate at 0.69.
- **F5:** At 10 days the excess return rises steadily with straightness: −5.47 %, −2.40 %, +4.50 % and +11.39 % across the four straightness quartiles of climbing coins in rising calm (about 16 cases each, mean straightness 0.08 to 0.76). The samples are small.
- **F6:** The brief's own measure, the share of up days over 10 days, points the same way but more weakly: t 2.02 at 5 days and 1.96 at 10 days, against 2.19 and 2.59 for straightness.
- **F7:** The gain is not one coin, one period or a few trades. BTC and ETH carry 2.28 and 2.24 of the 5.82 summed coin-day book returns. Leaving any one coin out keeps the Sharpe between 2.27 (ETH out) and 2.85. The top 10 of 337 trades make 27 % of the summed trade P&L. Every year from 2016 to 2020 is positive, while 2021 is flat (0.005).

## Ideas
- `107-02.e2.e1.e1.e2.e1_absolute-straightness-ten-day-continuation` (from F2, F3, F5, F7): In a rising, calm market, the straighter a coin's climb over its last 10 days (its 10-day net return as a share of the sum of its 10 absolute daily moves, read as it is and not against the coin's own recent paths), the more the coin rises over the next 10 days.
- `107-02.e2.e1.e1.e2.e2_steadiness-beyond-rise-size` (from F3, F4, F6): In a rising, calm market, among coins whose 10-day rises are of the same size, the straighter the path of that rise (net return over the sum of absolute daily moves), the more the coin rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.e profitable but not proven
backtest: 133-05.g3.d3_outsized-rise-in-uptrend_1d
idea tested: 133-05.g3.d3_outsized-rise-in-uptrend
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.6007 USD
---
## Findings
- **F1:** Most of the book's gain is the market's own rise, not timing. It earns 21.0 bps per coin-day (t 3.53 by day), of which 12.9 bps is the position times the coin's mean daily return; the timing that is left is 8.1 bps with t 1.19, which cannot be told from 0.
- **F2:** The gain comes from a few trades and a few years. The top 5 % of 1,847 trades make 14,158 of the 21,623 summed net percentage points (65 %). 2017 (+4.83), 2020 (+6.77) and 2021 (+7.92) carry the summed contribution, 2018 loses (-1.24), and windows w3, w8, w9 and w12 lose.
- **F3:** The book earns where the coin was already rising. The rising boxes hold 10.5 of the 19.8 points of summed contribution, with the book in a position on 67-72 % of their coin-days. Its mean gain per coin-day in a position is 46.8 bps in rising unknown and 74.2 bps in unknown unknown, against 15-18 bps in choppy unknown and falling calm.
- **F4:** The tested signal (an up day scaled by its 20-day mean absolute move, with a positive 20-day return) strengthens beyond the plan's 5 days. Its plain OLS slope t is 1.81 at 1 day (2,263 cases), 2.55 at 3 days (738), 2.71 at 5 days (394), 2.62 at 10 days (191) and 2.11 at 20 days (93). The plan's day-clustered t at 5 days was 1.95.
- **F5:** The effect sits in the most outsized up days only. On the 5-day grid, the top tercile of scaled up days with a positive 20-day return is followed by +6.46 % over the coin's normal 5-day move (median +0.23 %, 132 cases), against +1.50 % and +1.71 % for the low and mid terciles (medians -1.28 % and -0.98 %). This top tercile is +13.0 % in 2021 and +9.5 % in 2017, but negative in 2016 and 2018.
- **F6:** A down day inside a positive 20-day return is followed by a rise. The coin beats its normal move by +0.51 % the next day (t 2.29, 782 days) and +1.09 % over 2 days (t 2.31, 386 days), most in a rising trend (+0.80 % at 1 day, t 2.43). The move is graded: the slope of the next day's return on the scaled day is -0.0064 (clustered t -2.20), so a larger fall gives a larger rebound.
- **F7:** An up day inside a negative 20-day return is followed by a fall. The coin trails its normal move by -0.63 % the next day (t -2.83, 664 days) and -1.06 % over 2 days (t -2.45). In a choppy trend the 10-day shortfall is -5.74 % (t -3.15, 27 days). It is not graded by the size of the up day (slope t -0.08 at 1 day).

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-05.g3.d3.e1_outsized-uptrend-rise-ten-days` (from F4, F5, F3): The larger a coin's last daily rise compared with its mean absolute daily move over the last 20 days, while its 20-day return is positive, the more the coin's price rises over the next 10 days.
- `133-05.g3.d3.e2_uptrend-dip-quick-rebound` (from F6): The larger a coin's last daily fall compared with its mean absolute daily move over the last 20 days, while its 20-day return is positive, the more the coin's price rises over the next 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

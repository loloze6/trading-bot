---
line: 7.e profitable but not proven
backtest: 107-02.e2.e1.e1_calm-rise-path-efficiency_1d
idea tested: 107-02.e2.e1.e1_calm-rise-path-efficiency
step 5: not observable
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4556 USD
---
## Findings
- **F1:** Half of the book's gain is the coin's own drift: on 842 rising-calm days the book earns 44.8 bps a day, of which 21.6 bps is the market's rise and 23.2 bps is timing (t 1.98). Holding the same coin-days earns 54.5 bps a day.
- **F2:** The whole gain sits in the most confident positions. On coin-days in a position, the top forecast tercile (mean forecast 17.5) earns 142.7 bps a day on a next-day coin return of 124.7 bps. The middle and lowest terciles (forecast 7.4 and 0.2) earn 0.3 and 1.1 bps, on next-day returns of -2.7 and 8.0 bps.
- **F3:** Measured on the record's own grid, path efficiency predicts the move in rising calm, but only past a high level. At 10 days the top eff10 quintile (mean 0.71) is followed by +846 bps of unusual move. The other four quintiles give -577 to +42 bps. At 5 days the top two quintiles (0.33 and 0.70) give +209 and +437 bps, and the lower three give -61 to -166 bps.
- **F4:** Among climbs (past 10-day return > 0), eff10 is graded with the forward move: day-averaged t 2.34 at 10 days (54 days) and 2.02 at 5 days (107 days). Below 0 it predicts nothing (t 0.04 at 5 days, 60 days).
- **F5:** Straightness read over 20 days predicts at least as well inside a climb as over 10 days. eff20 has t 2.84 at 10 days (50 days) and t 2.78 at 5 days (99 days), against 2.34 and 2.02 for eff10.
- **F6:** The size of the rise adds nothing beyond straightness. The sign of the past 10-day return has t 0.04 at 5 days and -0.69 at 10 days. Next to eff10, past10's coefficient has t -0.71 and -0.83. Closeness to the 20-day high is stronger (t 3.72 at 5 days, 3.08 at 10 days among climbs), but that idea is already held (107-01.e1, 110-03.e2.e1).
- **F7:** Two coins and three windows carry the gain. BTC (+2.22) and ETH (+2.15) make up most of the summed gain of about 5.3, while LTC (-0.21, timing t -1.98), DOGE and ALGO lose. Without BTC and ETH the timing is 23.8 bps a day with t 1.39. Windows w11, w14 and w15 give +3.29, and w18 loses -0.32 even though its market part is +0.32.
- **F8:** The step-5 test failed on its count rather than its sign, with 98 grid days against the 100 required. The 5-day grid doubles the independent days (107 to 164 against 54 to 81), and on it the graded effect among climbs holds (F4, F5).

## Ideas
- `107-02.e2.e1.e1.e1_calm-twenty-day-straightness` (from F2, F3, F5, F6, F8): In a rising, calm market, the straighter a coin's climb over its last 20 days (its 20-day net return as a share of the sum of its 20 absolute daily moves), the more the coin rises over the next 5 days.
- `107-02.e2.e1.e1.e2_straight-climb-week-continuation` (from F2, F3, F4, F8): In a rising, calm market, the straighter a coin's climb over its last 10 days (its 10-day net return as a share of the sum of its 10 absolute daily moves), the more the coin rises over the next 5 days, with the rise growing fastest among the straightest climbs.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

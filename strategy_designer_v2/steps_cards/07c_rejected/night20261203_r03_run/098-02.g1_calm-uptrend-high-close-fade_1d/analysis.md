---
line: 7.c no effect
backtest: 098-02.g1_calm-uptrend-high-close-fade_1d
idea tested: 098-02.g1_calm-uptrend-high-close-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3982 USD
---
## Findings
- **F1:** On the explore half (w1 to w18, 5 coins, rising calm, non-overlapping 2-bar grid), the tested gradient is clearly present: the 2-day excess return falls with the close's location in the day's range (slope -0.0378, t -3.47, 458 cases; on the recorded short size, slope -0.0022, t -3.50). The full test found only t -0.94 on 1457 cases, so the ~1000 cases not shown here (the check half and the other seven coins) must run the other way or flat. The amended ideas below therefore face a real risk of failing the hidden windows.
- **F2:** The gradient comes mostly from the low end, and the high end is faint, as the brief itself warned. The 2-day excess by close-location quintile runs from +1.32 % at the lowest (day-clustered t 1.39, 61 days) to -1.09 % at the highest (t -1.83, 68 days). The top quintile minus the middle three is -1.38 % (Welch t -2.08).
- **F3:** Among rising calm days that closed up, the close's nearness to the high still grades the 2-day give-back (slope -0.057, t -3.01, 251 cases). The rise's size against the past 20-day swing adds nothing:
- **F4:** The effect peaks at 2 to 3 days and is gone within a week. The slope on close location has t -0.99 at 1 day, -3.47 at 2 days, -2.68 at 3 days and +0.48 at 5 days. The day's range does not change it (wide days t -2.19, narrow days t -2.16).
- **F5:** The give-back after closes nearest the high has the same sign in every window where it occurs (w3, w4, w11, w13, w14, w15, w18, means from -0.16 % to -10.6 %). It also has the same sign on the 4 coins with more than 6 cases (BTC -0.44 %, ETH -0.89 %, XMR -0.29 %, ZEC -4.1 %). ADA, with 6 cases, is the exception at +0.26 %.
- **F6:** The book could not earn from this, for three reasons:

## Ideas
- `098-02.g1.c1_calm-uptrend-up-day-high-close-fade` (from F1, F3, F4, F5, F6): In a rising, calm market, on a day that closed higher than it opened, the nearer the close sits to the top of that day's high-low range, the larger the coin's fall over the next two to three days.
- `098-02.g1.c2_calm-uptrend-high-close-three-day-fade` (from F1, F2, F4, F6): In a rising, calm market, the nearer a day's close sits to the top of its high-low range, the larger the coin's fall over the next three days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.c no effect
backtest: 098-02_close-stretch-above-low-fade_1d
idea tested: 098-02_close-stretch-above-low-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4183 USD
---
## Findings
- **F1:** The idea as tested, over 1 day, shows no grading. In choppy calm coin-days the day-clustered slope of the next-day excess return on the stretch is -0.0016 (t -0.82, 402 cases on 276 days), and on close location it is -0.0125 (t -1.23). Location by bin is not monotone either: closes in the 0.2–0.4 part of the range are followed by +0.85 % (t 1.89), against -0.84 % for the bottom 0–0.2 bin.
- **F2:** The effect shows over 2 days instead of 1. On non-overlapping 2-day cases in choppy calm, the clustered slope of the excess return is -0.0075 on the stretch (t -2.78), -0.0445 on close location (t -2.30), and -0.0115 on close location above the day's midpoint scaled by the day's width against its 30-day mean range (t -3.12), all on 202 cases over 139 days. Over 3 days it is gone again (stretch t -0.60, 134 cases).
- **F3:** Over 2 days the fall is concentrated in high closes. Closes in the 0.8–0.9 part of the range are followed by -4.95 % excess (22 cases, t -2.41) and closes in the 0.9–1.0 part by -1.89 % (22 cases, t -1.70). This compares with +0.92 % after closes in the 0.2–0.4 part and -0.07 % after closes near the low.
- **F4:** The 2-day fall after a close in the top fifth of the range has the same sign on every coin: ADA -6.19 % (3 cases), BTC -3.05 % (12), LTC -3.09 % (21, t -2.26) and XMR -3.79 % (8). It also has the same sign in every year: 2016 -2.61 % (t -2.15), 2018 -5.38 %, 2019 -2.66 %, 2020 -6.85 % and 2021 -2.16 %.
- **F5:** Over 2 days a high close is followed by a fall on narrow (-2.37 %), mid (-4.18 %) and wide (-3.28 %) days alike. Days that do not close high are followed by +0.97 % (t 1.39) when wide, so a wide day is followed by a fall only when its close is high.
- **F6:** Coins in choppy calm drift below their usual mean whatever the close: mean excess -0.37 % at 1 day (t -1.69, 402 cases) and -2.13 % at 5 days (t -2.22, 82 cases). Yet the book was short on 98 % of the regime's days with almost no grading and still lost: Sharpe -0.68, -10.37 bps a day on days in a position, at 0.77 trades a day and 0.34 % per trade.
- **F7:** The 2-day excess move after a high close is 1.9 % to 5.0 % (F3), about 5 to 15 times the 0.34 % cost of a trade. The tested 1-day unusual move was -0.05 %, which is -0.1 times that cost.

## Ideas
- `098-02.c1_stretch-above-low-two-day-fade` (from F1, F2, F4, F7): In a choppy calm market, the farther a coin's close sits above the day's low, measured against its average daily range over the past 30 days, the larger its fall over the next two days.
- `098-02.c2_high-close-wide-day-fade` (from F2, F3, F5, F7): In a choppy calm market, the higher above the day's midpoint a coin closes, scaled by how wide the day was against its average daily range over the past 30 days, the larger its fall over the next two days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

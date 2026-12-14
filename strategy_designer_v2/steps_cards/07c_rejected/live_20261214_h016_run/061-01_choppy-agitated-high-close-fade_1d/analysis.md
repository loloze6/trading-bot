---
line: 7.c no effect
backtest: 061-01_choppy-agitated-high-close-fade_1d
idea tested: 061-01_choppy-agitated-high-close-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5674 USD
---
## Findings
- **F1:** In choppy agitated bars, the close's location in the day's range predicts the next day, not the next two: the 1-day excess-return slope is -2.04 % per unit of location (t -2.16, cases of one day together, 600 cases on 416 days), while day 2 alone has a slope of +0.43 % (t +0.40, 597 cases), so the plan's 2-day grid dilutes it to -1.27 % (t -0.70, 300 cases).
- **F2:** On the short side the effect sits in the closes nearest the high: over the next day, the top fifth of close location in choppy agitated bars has a mean excess return of -1.01 % (t -1.83, 121 cases), against +0.55 % to +0.61 % in the middle three fifths and +1.16 % (t +2.06) in the bottom fifth; over 2 days the top fifth is -0.93 % (t -1.03).
- **F3:** The fade grows with how wide the day was against the coin's usual swing: by tercile of range over the 20-day volatility, the 1-day slope on close location is -4.18 % (t -2.75, 183 cases) in the widest days, -0.90 % (t -0.66) in the middle tercile and -2.24 % (t -1.19) in the narrowest.
- **F4:** The 1-day fade points the same way across coins and periods: BTC -1.70 % (t -1.07), ETH -1.05 % (t -0.61), LTC -2.55 % (t -1.63), ZEC -2.72 % (t -1.82); 2017 to 2020 all negative (-1.76 % to -4.68 %), 2021 flat (-0.11 %, t -0.06); windows w1-w9 -2.46 % (t -1.32) and w10-w18 -1.81 % (t -1.64).
- **F5:** Agitation carries part of it but not all: the 1-day slope is -2.04 % (t -2.16) in choppy agitated, -1.09 % (t -1.37) in choppy calm and +0.05 % (t +0.08) in rising agitated, yet over 2 days choppy calm is stronger (-2.39 %, t -1.87) than choppy agitated (-1.27 %, t -0.68).
- **F6:** The fade comes from up days: on days that closed higher the 1-day slope is -2.35 % (t -1.28, 316 cases), on days that closed lower +0.12 % (t +0.06, 281 cases).
- **F7:** As tested, the size cannot pay. The 2-day unusual move is -0.15 % per case (t -0.48, 662 cases) against a 0.31 % trade cost, and the book's Sharpe is -0.88. The 1-day move of the top fifth (-1.01 %) is about three times that cost.

## Ideas
- `061-01.c1_high-close-fades-next-day` (from F1, F2, F4, F7): In a choppy, agitated market, the nearer a coin's daily close sits to that day's high within the day's high-low range, the larger its fall over the next day.
- `061-01.c2_wide-high-close-day-fades` (from F3, F1, F2): In a choppy, agitated market, the wider a coin's day is against its usual daily swing over the past 20 days, and the nearer its close sits to that day's high, the larger its fall over the next day.
- `061-01.c3_up-day-high-close-reverses` (from F6, F1): In a choppy, agitated market, after a day on which the coin closed higher, the nearer that close sits to the day's high within the day's range, the larger its fall over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

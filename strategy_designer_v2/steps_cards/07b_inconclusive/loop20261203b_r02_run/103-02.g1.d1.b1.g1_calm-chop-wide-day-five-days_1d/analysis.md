---
line: 7.b inconclusive
backtest: 103-02.g1.d1.b1.g1_calm-chop-wide-day-five-days_1d
idea tested: 103-02.g1.d1.b1.g1_calm-chop-wide-day-five-days
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2471 USD
---
## Findings
- **F1:** Step 5's main measure is on the side the idea predicts but just short of the bar. Its 5-day slope t is 1.94 on 537 in-regime grid cases, and the top-third minus zero-forecast difference is +2.15 %. On the explore half the slope t is 1.76 on 108 cases.
- **F2:** Most of the gradient comes from narrow and average days drifting lower, not from wide days rising. On the explore half, zero-forecast cases show a mean excess 5-day return of -3.50 % (51 cases), against +1.24 % for positive forecasts and +0.78 % for the top third. Across the range-ratio quintiles the means run -3.68 %, -4.56 %, -0.04 %, +2.24 % and +0.92 %.
- **F3:** The slope points the idea's way at every horizon tested, but no horizon stands out clearly. The forecast slope t is 1.45 at 1 day (553 cases), 2.75 at 2 days (278), 1.36 at 3 days (183), 1.76 at 5 days (108), 0.48 at 7 days (77), 2.00 at 10 days (55) and 2.60 at 15 days (35).
- **F4:** The effect is positive in every coin and every year, but each slice is small. The per-coin 5-day slope t is 0.08 (BCH), 2.20 (ETH), 0.41 (XMR), 0.92 (XRP) and 0.18 (ZEC), on 12 to 26 cases each. By year it is 2.70 in 2019 (17 cases), 0.25 in 2020 (33) and 0.39 in 2021 (51).
- **F5:** The day's direction does not decide the effect, as the idea says. Wide days that closed down are followed by a +1.59 % excess 5-day return (35 cases), and wide days that closed up by +0.69 % (22 cases).
- **F6:** The market's own moves swamp the effect. The 5-day excess returns have a standard deviation of 4 to 11 % per forecast bin, against bin differences of 2 to 5 %. The coin's usual 5-day move is 11.34 %, and the size's unusual move is -0.28 % (t -0.48 over 335 days). The book's Sharpe is 0.34 but its Calmar only 0.036.
- **F7:** The test drew on few coins. The regime covers only 13 % of the coins' days, and only 5 coins (BCH, ETH, XMR, XRP, ZEC) ran in the explore half. The available daily data also holds BTC, LTC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO and ONDO, which this test did not use.

## Ideas
- `103-02.g1.d1.b1.g1.b1_calm-chop-wide-day-more-coins` (from F1, F3, F4, F6, F7): In a choppy, calm market, the next 5 days' return grows with how much wider the day's high-to-low range is than the coin's average daily range of the past 20 days, whichever way the day closed; the widest days come before the strongest 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

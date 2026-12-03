---
line: 7.c no effect
backtest: 040-02.b1_calm-downtrend-falls-continue-all-coins_1d
idea tested: 040-02.b1_calm-downtrend-falls-continue-all-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3930 USD
---
## Findings
- **F1:** On the explore half, in falling calm markets, a 3-day fall (the raw 3-day return over the 30-day mean daily range, below 0) was followed by a further decline beyond the coin's drift at every horizon. Over 3 days it was -1.86 % (t -2.28 with days taken together, 145 cases, 43 % up). Over 5 days it was -3.20 % (t -2.25, 85 cases), and over 10 days -5.19 % (t -1.78, 39 cases). This is the opposite of the verdict's +0.05 % excess decline (t 0.145) over all windows and coins, so the effect seen here is confined to part of the data.
- **F2:** The test's forecast did not mark the theme's situation cleanly. The standardisation over the forecast's past 60 values made it negative on 16 falling-calm grid cases where the coin had risen over 3 days. Those cases then rose +3.18 % beyond drift (t 1.66), so the forecast-negative cases declined only -1.36 % (t -1.76) against -1.86 % (t -2.28) for the true falls.
- **F3:** The continuation is not graded by fall size over 3 days. Among falls, the Spearman correlation of fall size with further decline was -0.023 (p 0.78, n 145). The fall-size terciles gave -2.32 %, -0.75 % and -2.47 %, and the forecast terciles -1.89 %, -0.82 % and -1.36 %.
- **F4:** Over 5 days the largest falls carried most of the continuation. The largest third of scaled falls (mean -2.01 range units) declined -7.90 % beyond drift (t -3.03, 29 cases), against +0.96 % for the middle third and -2.38 % for the smallest. Over 10 days the largest fifth of scaled 3-day returns declined -6.91 % (t -2.12, 16 cases).
- **F5:** The continuation belongs to falling calm only. The same 3-day falls rebounded in falling agitated markets (+1.57 % over 3 days, t 1.29, 64 cases) and in choppy agitated markets (+1.76 %, t 1.06). They were near zero in rising markets (+0.27 % agitated, +0.10 % calm).
- **F6:** The effect is concentrated in a few years and coins. By year it was 2018 -2.89 % (t -2.36, 78 cases) and 2019 -2.20 % (t -1.61), while 2020 went the other way (+3.37 %, 11 cases). By coin it was LTC -2.35 % (t -2.46, 74 cases) and BTC -1.86 % (t -1.90, 46), while XRP went the other way (+2.25 %, 5 cases).
- **F7:** Where the effect holds, it is large enough to trade. The 3-day continuation of -1.86 % per case is about 6 times the 0.32 % cost of a trade, against the verdict's total move of -0.05 % (-0.1 times the cost).

## Ideas
- `040-02.b1.c1_calm-downtrend-falls-five-days` (from F1, F4, F5, F7): In a falling, calm market, a coin that has fallen over the last 3 days keeps declining over the next 5 days, more so the larger that 3-day fall in units of its 30-day average daily range.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

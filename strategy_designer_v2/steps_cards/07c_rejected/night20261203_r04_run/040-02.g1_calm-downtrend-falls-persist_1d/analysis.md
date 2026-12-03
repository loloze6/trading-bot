---
line: 7.c no effect
backtest: 040-02.g1_calm-downtrend-falls-persist_1d
idea tested: 040-02.g1_calm-downtrend-falls-persist
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4118 USD
---
## Findings
- **F1:** The tested idea shows no effect over all its windows: the short's excess return over 3 days after a negative 3-day return is +0.05 % (t 0.15, 987 cases on 371 days), with a size of 0.023 of the coin's usual move and a total move of −0.03 % against a trade cost of 0.32 %. In the explore half alone (w1–w18) the same cases do point the idea's way: +1.47 % short excess over 3 days (157 cases, 97 days, day-clustered t 1.88), and 98 % of the bars where the forecast is below 0 have a negative 3-day return. So the windows not shown here must sit at or below zero, and they dilute the effect to nothing.
- **F2:** In the explore half the continuation grows with the horizon up to 5 days, then fades. The short excess after a 3-day fall in falling calm is +0.68 % at 2 days (t 1.24), +1.47 % at 3 days (t 1.88), +1.37 % at 4 days (t 1.24), +2.85 % at 5 days (t 2.14, 91 cases, 54 days) and +2.10 % at 7 days (t 0.82).
- **F3:** The 3-day test misses the grading, which shows over 5 days when the fall is measured against the coin's usual daily swing. Over 3 days the larger-fall tercile gives +1.16 %, against +1.62 % for the middle and +1.67 % for the smaller (slope t 0.46). Over 5 days the largest tercile of the swing-scaled fall gives +5.28 % (t 2.45, 30 cases), the middle +2.40 % (t 2.00) and the smallest +0.52 % (t 0.28). Swing-scaled falls beyond one usual 3-day swing give +6.65 % (t 2.76, 27 cases, 20 days), and the slope on the swing-scaled fall has t 2.70, against t 2.12 on the fall in percent.
- **F4:** The continuation is a feature of one period, and the market rebounded instead in later years. Over 3 days, cases in 2018 give −2.56 % long excess (t −2.95, 84 cases) and in 2019 −2.03 % (t −1.89), while 2020 gives +3.78 % (t +2.57, 16 cases). The book's trades follow the same split: +2.67 % net per trade in 2018 (178 trades), −3.05 % in 2020 and −1.97 % in 2021.
- **F5:** The continuation is specific to calm falling markets among the regimes. After a 3-day fall, the 3-day long excess is −1.47 % in falling calm (t −2.49), +1.37 % in falling agitated (t +1.62, a rebound) and about 0 in rising calm (t 0.00). By coin, LTC carries it (−2.09 %, t −2.25, 78 cases) and BTC follows (−1.49 %, t −1.65, 51 cases), while XRP points the other way (+2.40 %, 7 cases).

## Ideas
- `040-02.g1.c1_swing-scaled-falls-continue-five-days` (from F2, F3, F5, F1): In a falling, calm market, a coin that has fallen over the past 3 days keeps falling over the next 5 days. The further decline is larger the larger its 3-day fall measured against its usual daily swing over the past 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

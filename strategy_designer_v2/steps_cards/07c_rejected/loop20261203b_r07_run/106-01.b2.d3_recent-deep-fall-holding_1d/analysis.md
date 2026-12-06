---
line: 7.c no effect
backtest: 106-01.b2.d3_recent-deep-fall-holding_1d
idea tested: 106-01.b2.d3_recent-deep-fall-holding
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3755 USD
---
## Findings
- **F1:** The tested forecast does not grade the 10-day rise. In-regime cases, the coin's largest one-day fall of the past 10 days against the 10-day excess return, give a slope t of -1.10 (59 grid cases). The top tercile of that fall averages -6.2 % against +6.6 % for the bottom tercile, which points the other way. At 3 days the grading is flat (slope t 0.19, 205 cases; terciles +1.7 %, -0.2 %, +1.6 %).
- **F2:** What grades the rebound is the size of the latest down day itself, over a few days. Among in-regime down days, the larger that day's fall, the larger the excess return over the next 3 days (day-clustered slope t 2.67, 80 cases on 62 days, correlation 0.18). Over the next day the same grading has t 1.95 (270 cases, 193 days). Over 2 days it fades to t 1.14 (127 cases).
- **F3:** The brief's range-floor situation also grades over 3 days and not over 10. In-regime down days in the lowest tercile of their 10-day high-to-low range return +3.43 % excess over the next 3 days, the middle tercile -0.13 % and the top tercile -1.16 % (27/26/27 cases; slope t 1.74 on 62 days). After up days at the same range position the slope t is only 0.95 (115 cases).
- **F4:** The 3-day grading of down days by range position is positive in all five explored coins (correlations from 0.12 for ETH to 0.41 for XMR) and in every year (2017 0.47, 2019 0.35, 2020 0.12, 2021 0.33). Even so, the evidence is thin: 80 cases in total.
- **F5:** The grading lives in the brief's regime. For down days over 3 days, the correlation between a low range position and the excess return is 0.23 in choppy agitated (87 cases). Every rising and falling regime shows a correlation from 0.01 down to -0.21 (rising calm -0.21, rising agitated -0.09, falling calm -0.04).
- **F6:** The tested book did earn, but mainly from holding the coin. Its 10-day cases gained a total of +2.43 % against +1.80 % normal drift, an unusual move of +0.63 % with t 0.57. Its Sharpe fell 0.28 short of holding the coins, so the horizon of the tested idea dilutes the short rebound seen in F2 and F3.

## Ideas
- `106-01.b2.d3.c1_down-day-size-three-day-rebound` (from F2, F5, F6): In a choppy, agitated market, the larger a coin's fall on the latest day, the larger its rise over the next 3 days.
- `106-01.b2.d3.c2_range-floor-down-day-three-day-rebound` (from F3, F4, F5): In a choppy, agitated market, the lower a down day's close sits in the coin's 10-day high-to-low range, the larger the coin's rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

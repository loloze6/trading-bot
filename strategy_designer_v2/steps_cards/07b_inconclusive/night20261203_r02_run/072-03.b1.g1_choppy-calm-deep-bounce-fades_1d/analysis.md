---
line: 7.b inconclusive
backtest: 072-03.b1.g1_choppy-calm-deep-bounce-fades_1d
idea tested: 072-03.b1.g1_choppy-calm-deep-bounce-fades
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3729 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but falls short of the bar: step 5's slope is +0.00256 per forecast unit with a day-clustered t of 1.52 over 290 cases on 211 days, and the mean unusual move is +0.71 % per 10-day case (t 0.65); my grid count on the explore windows finds only 17 up-day cases in choppy calm at 10 days (slope t 2.36, naive), so the up-day condition leaves too few cases for this data.
- **F2:** The fall after a deep close is graded and present after down days as well as up days: in choppy calm at 10 days, the mean short-direction excess return by depth tercile is -0.43 %, +5.80 % and +6.79 % (14, 13 and 14 cases). After down days the mean excess return is +4.39 % (t 2.06, 24 cases), against +3.48 % after up days (t 1.05, 17 cases). Over all days the slope is 168 bp per unit of depth (t 2.13, 41 cases; day-clustered t 1.96 on 30 cases).
- **F3:** The effect belongs to the choppy calm market: at 10 days the mean excess return is +4.01 % (t 2.19) in choppy calm against -1.35 % (t -0.45, 39 cases) in choppy agitated. The slope is clearly positive only in choppy calm (t 2.13) and rising calm (t 2.02). Falling agitated shows the opposite (slope t -2.56, mean -5.34 %).
- **F4:** The tested forecast measured depth after a 60-bar standardisation, which reads the effect more weakly than raw depth does: on up days at 10 days the clustered t is 2.43 for raw depth against 1.76 for the standardised depth (15 cases; correlation between the two 0.85). Over all days at 10 days it is 1.96 against 1.69.
- **F5:** The effect is not steady across years or coins: at 10 days the slope t is 2.76 in 2020 (12 cases) and 0.92 in 2021 (18 cases), but -5.82 in 2016 (5 cases). BTC on up days has a slope t of 2.29 (6 cases), against 0.09 for BTC on down days. The test ran on only 4 coins (ADA, BTC, LTC, XMR), so more coins are needed for a clear answer.

## Ideas
- `072-03.b1.g1.b1_deep-bounce-fades-more-coins` (from F1, F5): In a choppy, calm market, on a day that closed up, the further the close sits below the coin's 20-day high, in units of its 20-day daily-return standard deviation, the larger its fall over the next 10 days.
- `072-03.b1.g1.b2_choppy-calm-deep-close-falls` (from F2, F3, F4): In a choppy, calm market, the further a day's close sits below the coin's 20-day high, in units of its 20-day daily-return standard deviation, the larger its fall over the next 10 days, whether that day closed up or down.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

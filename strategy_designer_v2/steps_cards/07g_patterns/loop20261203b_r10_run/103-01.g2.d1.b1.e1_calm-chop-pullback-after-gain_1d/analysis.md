---
line: 7.g patterns
backtest: 103-01.g2.d1.b1.e1_calm-chop-pullback-after-gain_1d
idea tested: 103-01.g2.d1.b1.e1_calm-chop-pullback-after-gain
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3857 USD
---
## Findings
- **F1:** In choppy calm bars, a day's width against the coin's 20-day swing does not predict the next days. On non-overlapping grids the slope t is -0.41 at 3 days (120 cases), -0.05 at 5 days (72 cases), +0.92 at 1 day (360) and -0.43 at 10 days (35). The width quintiles at 3 days run -1.7 %, +2.0 %, -3.0 %, +1.0 %, -1.4 % with no order, so the brief's own wide-day effect is not in these bars.
- **F2:** The tested pullback idea is absent. In choppy calm the close's position in its 20-day range has a slope t of +0.45 at 3 days, +1.98 at 5 days, +1.23 at 1 day and +1.67 at 10 days, all with the sign opposite to the idea. The step 5 size is -0.01 % per case with t -0.01 over 88 days.
- **F3:** The book loses where it trades, but too few days to say more. Its 31 held choppy calm coin-days earned -13 bps a day (t -0.49), by coin BTC -4 bps, LTC -27 bps and ZEC +24 bps. Against a 0.32 % cost per trade, the total move per case of +0.22 % is 0.7 times the cost.
- **F4:** The return after a day's own move (ret1z) and after a 5-day move (ret5z) shows nothing in choppy calm. The t values are -0.06 and -0.03 at 3 days, +0.70 and +1.43 at 5 days, and -1.37 for ret1z at 1 day. Volume against its 20-day mean shows nothing either (t +0.61 at 3 days, +0.17 at 5 days).
- **F5:** The weekday splits do not hold across horizons. In choppy calm, Wednesday-start 3-day grids show -4.3 % excess (t -4.9, 21 cases), but the 1-day Wednesday is -0.5 % (t -0.55, 62 cases). Thursday at 1 day is -1.3 % (t -2.4, 63 cases), and over all regimes Thursday is +0.18 % (t +0.91). Among the 7 weekdays × 3 horizons tested, none repeats across horizons.
- **F6:** Among about 40 tests, the only width slopes above 2 are outside this research's box: falling agitated (t +2.22, 116 cases) and rising with unknown agitation (t +3.19, 92 cases). In choppy calm it is -0.41, and in rising calm and falling calm it is -0.22 and -0.92.
- **F7:** Choppy calm is thin in this record: 148 three-day grid cases, 86 five-day cases and 438 daily cases. Of the daily cases, 196 fall in w18 and 4 windows have 10 or fewer, so no pattern above has the cases or windows to stand apart from the many angles tried.

## Ideas
- No ideas: In choppy calm, long, none of the angles I tested stands out from chance. These were the day's width, its close location, 1- and 5-day moves, the 20-day return and range position, volume, swing level, weekday, the held positions and the windows, at 1, 3, 5 and 10 days. The only borderline sign (range position, t 1.98 at 5 days) is a continuation of nearness to the high, which the regime map already holds in choppy calm long (035-01.b1, 067-02.b1.b1.d3).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

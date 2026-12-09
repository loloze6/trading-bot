---
line: 7.c no effect
backtest: 114-02.g1.b2_turn-of-month-sharp-fall-rebound_1d
idea tested: 114-02.g1.b2_turn-of-month-sharp-fall-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4532 USD
---
## Findings
- **F1:** On the explore windows (w1 to w18), the tested cases do earn what the idea says: 71 cases on 42 days in rising agitated, forecast-weighted next-day excess +2.21 % (t 2.73), unweighted +1.47 % (t 2.09). Since the full test gave -0.34 % (t -0.43, 221 cases), the roughly 150 cases in the windows not shown here must run clearly the other way. The effect is not lasting across periods.
- **F2:** Even on the explore windows the effect sits in few years and in the sharpest falls. By year, next-day excess was +0.10 % in 2017 (9 cases), +1.56 % in 2020 (20 cases, t 1.38) and +1.81 % in 2021 (39 cases, t 1.72). The upper half of forecasts gave +2.63 % (t 2.60, 36 cases) against +0.28 % (t 0.31, 35 cases) for the lower half. Month-turn days falling more than one usual swing gave +4.21 % (t 4.67), but that is only 11 cases on 8 days.
- **F3:** On the explore windows the rebound grows with the holding time out to 3 days: the weighted excess is +2.21 % at 1 day (t 2.73), +2.83 % at 2 days (t 2.28) and +5.64 % at 3 days (t 2.92), then fades to +4.23 % at 5 days (t 1.62). All 62 month-turn down days in rising agitated show the same shape, at +1.46 % / +2.03 % / +2.65 % / +0.30 % (t 1.98 / 1.83 / 1.79 / 0.15).
- **F4:** The brief's base effect only partly shows on the explore windows. Over the 4-day turn block (last day plus days 1 to 3), the excess return per coin-turn was +2.25 % (t 2.67, 141 coin-turns), but only 49.6 % of those turns were positive, so a few large turns carry the mean. By year it ranged from +1.44 % (t 4.55) in 2021 to -0.64 % (t -1.53) in 2020.
- **F5:** Volume does not back the brief's scheduled-buying mechanism. Against the usual volume for the same weekday, volume on month-turn days was lower, not heavier: -7.3 % on the last day (t -1.70), -8.3 % on the 1st (t -1.65), -5.6 % on the 2nd (t -0.98) and -10.1 % on the 3rd (t -1.90). Other days were +2.2 % (t 2.21).
- **F6:** Outside the rising agitated regime, month-turn down days do not rebound the next day. Excess was -0.62 % in choppy calm (27 cases), -0.53 % in falling calm (44 cases, t -1.11) and +0.38 % in rising calm (35 cases, t 0.54). Only rising agitated reached t 2 (+1.46 %, t 2.43, 62 cases).

## Ideas
- `114-02.g1.b2.c1_month-turn-fall-rebound-three-days` (from F1, F2, F3, F6): In a rising, agitated market, on the last day of a month and the first three days of the next, the larger a coin's one-day fall relative to its typical daily swing over the past 20 days, the more its price rises over the next three days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

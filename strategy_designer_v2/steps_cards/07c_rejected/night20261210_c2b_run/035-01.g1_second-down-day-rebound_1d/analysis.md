---
line: 7.c no effect
backtest: 035-01.g1_second-down-day-rebound_1d
idea tested: 035-01.g1_second-down-day-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3895 USD
---
## Findings
- **F1:** In falling agitated bars of the explore half, a down day that follows a down day (68 cases, 49 days) is followed by a graded rebound that is weak at the plan's one-day horizon but strong over two to three days: the slope of the excess return on the fall in 30-day swings is +307 bps per unit at 1 day (day-clustered t 1.62), +696 bps at 2 days (t 3.10) and +763 bps at 3 days (t 2.96).
- **F2:** The grading is monotone across the size of the second-day fall: by tercile (mean z 0.11, 0.38, 0.93), the 1-day excess return is -183, +65 and +103 bps, and the 2-day excess return is -282, +55 and +263 bps. The smallest second falls keep falling, so the mean over all cases is near zero (-6 bps at 1 day, +11 bps at 2 days) even though the slope is positive.
- **F3:** The 2-day graded rebound after a second down day points the same way on every coin and every year, but XMR carries much of its strength. On the 2-day horizon the clustered slope t is 1.48 for ATOM (12 cases), 1.25 for ETH (15), 1.88 for LTC (27) and 6.34 for XMR (14). By year it is 1.85 in 2019, 1.95 in 2020 and 2.46 in 2021. On a non-overlapping 2-day grid it holds at +774 bps per unit with t 2.15 (39 cases, 27 days).
- **F4:** Measuring the situation as the two-day fall in 30-day swings (scaled by √2) instead of the second day's fall alone grades the rebound more strongly: slope t 2.47 at 1 day, 3.47 at 2 days and 2.85 at 3 days (68 cases, 49 days).
- **F5:** The test's forecast is the second-day fall standardised over its own last 60 values. That blurs the raw grade: its correlation with the raw z is 0.93, and the 1-day slope t on the forecast is 1.88 against 3.10 on the raw z at 2 days. The 82 forecast-positive bars of the explore half earn -15 bps of excess the next day, consistent with a one-day horizon catching only the start of the move.
- **F6:** A down day after an up day in falling agitated markets rises on average but not graded: 86 cases, +112 bps excess at 1 day (t 2.39), with a slope t of only 0.96 at 1 day and 1.10 at 2 days. The graded part of the theme lives in the second consecutive down day, not the first.

## Ideas
- `035-01.g1.c1_second-down-day-two-day-rebound` (from F1, F2, F3, F5): In a falling, agitated market, when a coin's down day follows another down day, the larger that day's fall relative to its 30-day daily swing, the larger its rise over the next two days.
- `035-01.g1.c2_two-day-fall-rebound` (from F4, F2, F3): In a falling, agitated market, when a coin has closed down two days in a row, the larger its two-day fall relative to its 30-day daily swing, the larger its rise over the next two days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

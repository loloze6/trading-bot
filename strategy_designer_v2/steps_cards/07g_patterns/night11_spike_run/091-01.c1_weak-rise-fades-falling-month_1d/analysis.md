---
line: 7.g patterns
backtest: 091-01.c1_weak-rise-fades-falling-month_1d
idea tested: 091-01.c1_weak-rise-fades-falling-month
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3702 USD
---
## Findings
- **F1:** Among coins down over the past 30 days, rises of more than 2 usual daily moves are not given back. On the non-overlapping 3-day grid they are followed by -0.20 % excess over 3 days (t -0.06, 31 cases on 20 days), and rises of 1 to 2 usual moves by +0.95 % (t 0.77, 76 cases on 49 days), so the brief's large-rise fade is not in these bars.
- **F2:** Small rises of 0 to 0.5 usual moves in a falling month are followed by -0.69 % excess over 3 days (t -1.06, 291 cases on 150 days). That points the tested idea's way but cannot be told from 0, consistent with step 5's no-effect verdict (t -1.21, 2435 cases).
- **F3:** The book loses money steadily rather than in one stretch: 14 of the 18 explore windows have a negative daily Sharpe, ranging from -2.54 to +2.21 per window, against an overall Sharpe of -0.195.
- **F4:** Graded 30-day momentum, scaled by the coin's usual move, earns +0.25 % per 3-day case (t 1.43, 2174 cases on 565 days) and +0.51 % per 7-day case (t 1.08, 873 cases on 227 days). Its sign flips across years, from -0.14 % in 2016 and 2018 to +2.12 % in 2017, so it is not reliable.
- **F5:** The largest single bucket among the roughly 60 groupings examined is the second quintile of the scaled 30-day return at 7 days: -4.02 % excess (t -2.36, 174 cases). It sits between two quintiles near 0 (-0.17 % and +0.24 %), so it is not graded and does not stand out from chance at that many looks.
- **F6:** Saturday's bars are followed by +2.14 % excess over 3 days (t 1.94, 293 cases on 77 days), but the year means go both ways (-2.0 % in 2016, -1.0 % in 2020), so it is not a stable pattern.
- **F7:** Down days in a falling month, shorted in proportion to their size, gain +0.06 % per 3-day case (t 0.19, 587 cases on 238 days), so there is no continuation after them either.

## Ideas
- No ideas: Across the forecast's buckets, the falling-month up and down days, the 30- and 60-day trend, the close position and the range, the prior 3-day move, weekdays, years and windows, no pattern reaches a t that stands out given the roughly 60 groupings examined. The brief's own effect, large rises in a falling month being given back, is absent (F1), so the theme's effect is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

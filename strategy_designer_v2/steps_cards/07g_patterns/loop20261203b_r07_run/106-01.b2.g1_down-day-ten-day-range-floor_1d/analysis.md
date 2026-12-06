---
line: 7.g patterns
backtest: 106-01.b2.g1_down-day-ten-day-range-floor_1d
idea tested: 106-01.b2.g1_down-day-ten-day-range-floor
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4104 USD
---
## Findings
- **F1:** In choppy agitated down days, the grading by the close's position in its 10-day range is weak at every horizon: the slope of the 3-day z-scored excess return on the negated position has a mean t of 1.72 across the three grid offsets (minimum 1.24, about 93 cases each), and the 1-day slope's t falls from 1.57 to 1.14 when the cases of one day are taken together (285 cases on 205 days).
- **F2:** Shortening the range to 5 days gives the strongest grading anywhere, and it is still not clear of chance: t 1.98 at 1 day (296 cases) and a mean t of 1.59 at 3 days. Lengthening it removes the grading: 20 days gives t 0.62 to 0.78, and 30 days turns negative (t -0.51 to -0.85).
- **F3:** The brief claims the grading is stronger after down days than after up days. The data does not show that as a clear difference. Up days grade with t 0.52 at 1 day and 0.57 to 1.11 at 3 days, while all days pooled grade with t 2.14 at 1 day and 1.46 to 2.04 at 3 days, about as strongly as down days alone.
- **F4:** The down-day grading is not stable by year or by coin. The 1-day slope's t is 1.17 in 2017, -0.20 in 2019, 0.15 in 2020 and 1.67 in 2021. By coin it ranges from -0.25 for ETH to 1.60 for LTC, and no coin reaches 2.
- **F5:** Down-day returns by 3-day range-position bucket are not monotone. The 0.2 to 0.4 bucket shows +4.9 % excess (t 3.14, 23 cases), but the lowest bucket shows only +1.5 % (t 0.48, 22 cases). Across grid offsets, the lowest-30 % down-day cases average +2.7 % to +4.7 % against -0.6 % to +1.1 % for the rest, from only 25 to 42 cases per offset.
- **F6:** The other angles show nothing clear among roughly 40 groupings. A close in the bottom fifth of the day's own range gives +4.8 % over 3 days (t 3.19, 31 cases), but the next bucket gives -2.6 % (t -1.85), so it is not graded. This low-close rebound in choppy agitated longs is also already held on the map (076-02, 077-01, 077-03). Weekday, volatility level, day-range width and the 1-day or 5-day prior return show no graded pattern; the largest weekday t is 3.0 for Monday, which is not credible after this many looks.

## Ideas
- No ideas: Across the range lengths (5 to 30 days), the horizons (1 to 5 days), the down-versus-up split, years, coins, weekdays, volatility, range width and day-close position, no pattern beyond the tested one's weak grading clears chance (the best is t 1.98 for a 5-day range at 1 day, falling under 2 at other horizons), and the one strong bucket (a low close in the day's range) is ungraded and is already held on the regime map.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 091-01.c2.g1_agitation-graded-up-day-fade_1d
idea tested: 091-01.c2.g1_agitation-graded-up-day-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3722 USD
---
## Findings
- **F1:** On the explore windows, the tested idea's short cases are not graded by the forecast. The next-day drift-adjusted return is -0.99 % (t -0.83, 44 cases) in the third with the largest |forecast|, -1.96 % (t -1.78, 43) in the middle third and -0.15 % (t -0.10, 44) in the smallest third. This matches step 5's failed supporting check (larger half minus smaller half -0.15 %).
- **F2:** The give-back on the short cases points the same way in every year shown, but no year can be told from chance: -1.45 % (t -1.52, 18 cases) in 2018, -1.44 % (t -1.28, 14) in 2019, -0.91 % (t -0.93, 40) in 2020 and -0.88 % (t -0.52, 59) in 2021.
- **F3:** Large one-day rises in falling coins, the brief's own situation, are too few here to read. Rises of 1 to 2 usual moves are followed by -0.25 % next day (t -0.34, 45 cases), and rises above 2 usual moves by -1.96 % (t -1.63, 13 cases), with 3-day grid returns of -2.66 % (t -1.05, 12) and -2.75 % (t -0.85, 8).
- **F4:** In falling coins, the strongest cell is near-flat up days of 0 to 0.3 usual moves, at -1.22 % next day (t -2.12, 105 cases). The neighbouring near-flat down days (-0.3 to 0) also fall, -0.73 % (t -1.41, 100), while down days of -1 to -0.3 usual moves rise, +0.69 % (t 1.89, 164). The pattern is not monotone in the day's move, and a t of about 2 is what one of the roughly 70 groups examined would show by chance.
- **F5:** Over all bars, small days (|z| under 1) tend to reverse the next day by +0.27 % (t 1.44, 935), +0.34 % (t 1.37, 789) and +0.22 % (t 0.92, 682) across three size bands, so the reversal is not graded. It is about equal after up days (+0.26 %, t 1.28) and down days (+0.30 %, t 1.38). It shows in only one coin (BCH +0.51 %, t 2.15) and one year (2020 +0.49 %, t 2.18), and 2016, 2017 and 2019 are negative.
- **F6:** For small up days in falling coins, the wider the day's range against the usual move, the larger the next-day fall: -0.38 % (t -0.75, 89), -0.50 % (t -0.91, 85) and -0.94 % (t -1.83, 89) by tercile. The ordering is monotone, but no tercile reaches t 2.
- **F7:** Other angles show nothing apart from chance:
- **F8:** The book is in a position on 5.4 % of its coin-days. On those days its returns range from -2.45 % (5th percentile) to +3.05 % (95th), around a median of -0.04 %, so a few days carry its result.

## Ideas
- No ideas: Across about 70 groups by move size, profile, coin, year, weekday, range and close position, no pattern stands far enough from chance to count. The best cells sit at t of about 2 (F4, F5, F6) and are not graded or not consistent across coins and years, and the brief's own large-rise cases are too few to read (F3).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

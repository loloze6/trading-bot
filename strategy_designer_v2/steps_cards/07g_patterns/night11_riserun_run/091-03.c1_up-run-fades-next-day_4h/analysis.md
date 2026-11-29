---
line: 7.g patterns
backtest: 091-03.c1_up-run-fades-next-day_4h
idea tested: 091-03.c1_up-run-fades-next-day
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5424 USD
---
## Findings
- **F1:** The tested effect is real only for 2-bar runs and is not graded. In a falling market, on the non-overlapping 1-day grid, a 2-bar up run was followed by an unusual move of -1.51 % (t -2.91, 199 cases, 136 days). Runs of 3 bars gave -0.39 % (t -0.54, 106 cases) and runs of 4 bars gave -0.57 % (t -0.78, 47 cases). The verdict's check agrees: runs of 3 or more minus runs of 2 is -0.08 %, Welch t -0.33.
- **F2:** The 2-bar fade in falling markets is spread unevenly across years and cannot be told from 0 in any single year. 2018 gives -1.53 % (t -1.08, 39 cases), 2016 gives -0.47 % (8 cases), 2017 gives +7.5 % (3 cases) and 2019 to 2021 give about -0.2 % to 0 %.
- **F3:** In a falling market, the next-day move runs against the size of the past day's rise, not against the run's length.
- **F4:** The same scaled reversal shows in rising agitated markets (slope -0.0081, t -3.89, 703 cases). It is carried by the low side: the bottom quartile gave +1.81 % (t 2.56) while the top quartile gave -0.41 % (t -0.60). It is therefore a rebound after falls, not a fade after rises.
- **F5:** The book loses mainly on trades held far beyond the 1-day horizon.
- **F6:** Choppy agitated markets, the map's empty short cell, are thin in these windows (114 grid cases). They show no short pattern: the top quartile of the 1-day move gave -1.27 % (t -1.37), and the slope on the scaled move is -0.0043 (t -0.78).
- **F7:** Hour and weekday show nothing that stands out once the number of angles is counted. The 1-day grid falls mostly on the 00:00 bar (8,814 of 9,894 cases). Every weekday has |t| ≤ 1.25, and the only hour with |t| above 2 is 04:00 (-0.69 %, t -2.35, 283 cases).

## Ideas
- No ideas: The only graded pattern that stands out, a fade after a large one-day rise in a falling agitated market (F3), repeats the bounce-fade strategies the profile map already holds there (falling agitated short: 074-01.g1.d1, 060-01.g1.d2.d1 and the 074-01 family). The rising agitated reversal (F4) is the held rebound-after-falls family. The run-length effect itself is neither graded (F1) nor steady across years (F2). The empty choppy agitated short cell shows no signal on 114 cases (F6), and hour and weekday show nothing beyond chance (F7). So no new pattern here earns an idea.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

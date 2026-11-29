---
line: 7.c no effect
backtest: 091-01_down-month-closing-low-rebound_1d
idea tested: 091-01_down-month-closing-low-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4841 USD
---
## Findings
- **F1:** The test found no effect. On the plan's 5-day grid, cases in the down-month regime fell short of the coin's normal 5-day move by -1.75 % (t -1.75, 719 cases). The excess return barely depended on distance from the low (slope on log distance -0.068, t -1.05, 562 cases). The verdict's own slope t was only +0.97.
- **F2:** In a down month the market kept falling instead of rebounding, and fell most when the close had already bounced far off the month's low. Closes more than 20 % above the 30-day closing low ran -2.71 % below normal over 5 days (t -2.44, 206 cases). Closes 10-20 % above it ran -1.10 % (t -0.86). All non-new-low cases together ran -2.22 % (t -2.43, 616 cases).
- **F3:** New 30-day closing lows in a down month were followed by +1.07 % excess over 5 days (t 0.39, 103 cases), against -2.22 % for the other closes. The difference has the brief's sign, but the rebound itself cannot be told from 0 at any horizon: +0.79 % at 1 day (t 1.03), +1.64 % at 10 days (t 0.47), +5.60 % at 20 days (t 0.81).
- **F4:** The rebound after a new low depends on how deep the 30-day fall is.
- **F5:** After a shallow 30-day fall (0 to -15 %), the nearer the close to the low, the larger the further fall over 5 days: -10.06 % at a new low (t -2.92, 10 cases), -3.81 % within 5 % of it (t -1.89, 47 cases), -0.20 % at 5-10 % (t -0.13), -0.35 % at 10-20 % (t -0.24).
- **F6:** The continuation after a far-from-low close in a down month was spread across coins, sharpest in ADA -4.07 % (t -3.02, 25 cases) and DOGE -8.02 % (t -3.03, 16 cases), and was strongest in 2021 at -2.40 % (t -1.68, 155 cases). In up months the same far closes ran +1.89 % (t 1.05, 390 cases), and closes within 5 % of the low in an up month lost -4.54 % (t -3.27, 11 cases).
- **F7:** The idea's measured size is an unusual move of -0.39 % per case over 5 days (t -1.01, 1059 days), a strength of -0.021. The total move of +0.20 % is 0.5 times the 0.37 % cost of a trade, so the tested long cannot pay as built.

## Ideas
- `091-01.c1_down-month-bounce-fails` (from F2, F6, F1): In a coin whose 30-day return is negative, the further its daily close sits above the lowest close of the past 30 days, the larger its fall over the next 5 days.
- `091-01.c2_deep-fall-new-low-rebound` (from F4, F3): In a coin whose 30-day return is negative, a daily close at a new 30-day closing low is followed by a rise over the next 5 days that is larger the deeper the coin's 30-day fall.
- `091-01.c3_shallow-fall-new-low-breakdown` (from F5, F4): In a coin whose 30-day return is negative but shallow, the closer its daily close sits to the lowest close of the past 30 days, the larger its further fall over the next 5 days, with the largest fall at a new 30-day closing low.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

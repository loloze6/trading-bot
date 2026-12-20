---
line: 7.g patterns
backtest: 135-01_choppy-agitated-two-day-fall-reversal_1d
idea tested: 135-01_choppy-agitated-two-day-fall-reversal
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4434 USD
---
## Findings
- **F1:** In the tested regime, choppy agitated, the sign of the reversal shows up overall but not in falls and rises alike: on the 10-day grid there were 39 cases on 33 days, with a mean excess of +5.57 % (t 1.50) and a slope of excess on the signed two-day scaled move of -0.0714 (t -2.23). That slope is carried by falls: 13 cases with a mean move back of +14.9 % (t 1.63, 12 days). Rises gave 26 cases with a move back of -0.88 % (t -0.35, 22 days).
- **F2:** In choppy agitated, a two-day rise is not undone; the mean "move back" after a rise is negative at every horizon: -0.67 % at 3 days (t -0.48, 76 cases), -1.40 % at 5 days (t -0.59, 49), -7.39 % at 7 days (t -2.23, 23), -0.88 % at 10 days (t -0.35, 26) and -19.4 % at 14 days (t -1.86, 11). So the brief's mirror half fails, and the one |t| above 2 does not hold across horizons.
- **F3:** The 5-day rise-side result in choppy agitated comes from one year and is split by coin: 2017 gave -12.6 % over 10 cases, while 2019 to 2021 gave +0.7 % to +2.7 %. LTC gave -3.7 % over 24 cases and XRP +8.5 % over 6.
- **F4:** In falling calm, a two-day fall is followed by more fall rather than a rebound: -1.44 % at 3 days (t -2.07, 186 cases, 117 days) and -3.00 % at 5 days (t -2.58, 122 cases, 71 days). It is not graded by the fall's size (slope t 0.05 and -1.58). This is the falling-calm-short behaviour the map already holds with 8 strategies.
- **F5:** In rising calm, a larger two-day rise is followed by a larger further rise: the slope of the move back on |z| is -0.113 (t -3.21, 50 cases) at 5 days, -0.195 (t -4.12, 34) at 7 days and -0.198 (t -2.79, 23) at 10 days. The slope of the 10-day excess on the 5-day scaled return is +0.0765 (t 3.26, 53 cases). This is the calm-rise continuation that 27 held rising-calm long strategies already capture.
- **F6:** No other angle stands out beyond chance across the roughly 100 groups examined:
- **F7:** The book's gain is thin and concentrated: over 2,172 days it earned a mean of 4.87 bps a day with a 1.456 % daily standard deviation. The 5 % of active days with the largest absolute returns carry 82.3 % of its net sum.

## Ideas
- No ideas: The brief's own effect is not two-sided here: rises in choppy agitated keep going rather than reversing (F1–F3). The only patterns standing out across the ~100 groups examined repeat cells the regime map already holds well, falling-calm-short continuation (F4) and rising-calm-long graded continuation (F5). Nothing else stands out beyond chance (F6).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

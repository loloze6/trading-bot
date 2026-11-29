---
line: 7.c no effect
backtest: 091-02_spike-give-back-after-first-day_1d
idea tested: 091-02_spike-give-back-after-first-day
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3696 USD
---
## Findings
- **F1:** The tested give-back is not there. In a falling market, short cases after a rise gained an unusual move of only +0.19 % per case over 3 days, with a fall counted positive (t 0.68, 3016 cases on 1034 days). That is 0.017 of a usual 9.13 % move, and the total move is -0.07 %, against a cost of 0.32 % a trade. The book lost 10.6 % a year (Sharpe -0.50).
- **F2:** The market did the opposite one step later. On falling-market rise days (z > 0, 1377 daily grid cases), the coin's excess return from the close of the day after the rise over the next day grows with the rise. The slope on z is +0.0067 (t 2.81). The top fifth of rises gained +1.00 % against -0.27 % for the bottom half (Welch t 2.88).
- **F3:** There is no give-back on the first day either. After falling-market rises of more than 1.5 usual moves, the next day's excess return was +0.07 % (t 0.10, 127 cases). On the 3-day grid, the excess return measured from the day after the rise was positive in every z bin above 1, between +1.4 % and +4.0%. The 3-day slope on z was +0.0077 (t 1.35, 489 cases).
- **F4:** The continuation also shows outside the falling profile, and more strongly. In non-falling markets the 3-day excess return from the rise close rises with z: slope +0.030, t 4.65, 750 cases. A strong rise is followed by more rise, not by a fade, wherever it occurs.
- **F5:** Inside the falling profile, a deeper 30-day fall comes with a larger later rise, on few cases. For rises above 1 usual move, the 3-day excess return from the day after was +4.1 % in the deepest third of 30-day falls, against +2.0 % and +2.5 % in the milder thirds (29, 28 and 29 cases).
- **F6:** Large rises do not fade consistently on any coin or in any year. Over 3 days after rises above 1.5 usual moves, the mean excess return was positive (no fade) on BCH (+2.4 %, 13 cases) and XMR (+2.7 %, 8). It was negative (a fade) on XRP (-3.2 %, 11) and LTC (-4.7 %, 7). By year it ran from +10.7 % in 2017 to -5.3 % in 2020.
- **F7:** Off the theme, falling-market down days do rebound, and the rebound grows with the fall. The next day's excess return has a slope of -0.0073 on z (t -3.46, 1541 cases). After falls larger than 1.5 usual moves it was +1.05 % (t 2.14, 195 cases).

## Ideas
- `091-02.c1_falling-market-spike-continues-day-two` (from F1, F2, F3, F6): In a falling market, the larger a coin's one-day rise measured in its usual daily moves (its daily return divided by the standard deviation of its daily returns over the past 30 days), the more the coin keeps rising from the end of the day after the rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

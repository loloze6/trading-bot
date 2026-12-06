---
line: 7.g patterns
backtest: 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d
idea tested: 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4417 USD
---
## Findings
- **F1:** In choppy calm bars (2-day grid, 180 cases), the narrowest fifth of days by range against the 20-day average range (0.22 to 0.60) is followed by an excess 2-day return of −2.94 % (day-clustered t −3.16, 29 days), while the widest fifth gets +0.65 % (t 0.54); the Spearman correlation of range ratio with the excess 2-day return is 0.155 (p 0.038). The drop is all on the narrow side; wide days do not rise measurably above the coin's drift.
- **F2:** Close location carries the effect more than width does. In a rank regression of the excess 2-day return on range ratio, volume ratio and close location (219 cases), close location has beta −0.051 (t −3.10) and range ratio +0.039 (t 1.46). The days closing in the top fifth of their range lose −3.09 % (t −2.70), while the bottom fifth sits at +0.01 % (t 0.01).
- **F3:** Days with the lowest fifth of volume against its 20-day mean are followed by −2.71 % over 2 days (day t −3.22, 32 days), and the higher fifths show nothing (−0.98 % to +0.60 %, |t| < 0.9). Volume ratio is 0.79 rank-correlated with range ratio and adds nothing once range and close location are in (t −0.23). So the quiet-volume day and the narrow day are the same day.
- **F4:** The book's own forecast splits the cases cleanly. Cases with forecast 0 lose −1.2 % to −2.1 % over 2 days (lowest volume tercile −2.51 %, day t −3.16). Cases with forecast above 10 gain +1.32 % (t 1.53). Inside the positive-forecast cases, volume terciles give +0.34 %, +2.10 % and +1.41 %, all with t < 1.9, so volume does not grade the long side.
- **F5:** Over 5 days, nothing grades the long side. Range ratio has rho 0.137 (p 0.25) and distance from the 20-day high has rho 0.196 (p 0.10), on 72 cases. Weekday, year, coin, 20-day volatility, 5-day return and 20-day return show no group that stands out once corrected for the more than 20 angles looked at.
- **F6:** The whole in-regime sample drifts below the coins' normal drift in every year of the explore half (2016 −1.0 %, 2018 −1.8 %, 2019 −1.3 %, 2020 −1.2 %, 2021 −0.1 % per 2 days). The book is flat on 0-return days in 6 of 16 windows. Its weakness, Calmar 0.45 against the 0.75 needed, comes from a thin regime (11 % of the coins' days), not from a missed long pattern.

## Ideas
- No ideas: Every pattern that stands out here (narrow, quiet or high-closing days in choppy calm markets drift lower: F1, F2, F3) is a short-side effect, which this long-only research cannot use and the tested book already avoids by staying flat (F4). No long-side pattern beyond the tested wide, low-close idea, which the map already holds as "calm chop wide low close", passes the bar set by the more than 20 angles looked at (F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

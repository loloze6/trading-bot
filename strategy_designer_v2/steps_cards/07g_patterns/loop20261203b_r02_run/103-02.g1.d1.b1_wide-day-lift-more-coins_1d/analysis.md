---
line: 7.g patterns
backtest: 103-02.g1.d1.b1_wide-day-lift-more-coins_1d
idea tested: 103-02.g1.d1.b1_wide-day-lift-more-coins
step 5: confirmed
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5862 USD
---
## Findings
- **F1:** In choppy calm bars, on the non-overlapping 2-day grid, the narrowest fifth of days (range 0.36 to 0.65 of the 20-day mean range) is followed by a 2-day return 3.10 % below the coin's drift (t -2.47, 45 cases). The two widest fifths are followed by +1.75 % and +1.09 % (t 1.49 and 0.93). The rank correlation of range ratio with the 2-day excess return is 0.20 (p 0.003, 223 cases). The tested effect is real, but most of it is the weak return after narrow days rather than the rise after wide ones.
- **F2:** Over 5 days the range ratio ranks the excess return more strongly: Spearman 0.27 (p 0.011, 88 non-overlapping cases), with the two narrowest fifths at -3.68 % and -4.56 %. In a joint day-clustered regression with log volume ratio and close location, the log range ratio's slope on the 5-day excess return has t 3.21, against t 0.79 at 2 days and t 0.70 at 1 day.
- **F3:** Among wide days (range ratio above its in-regime median), those closing in the lowest third of their range (close location 0.06 to 0.40) are followed by +3.26 % over 2 days (t 2.09, 40 cases). Those closing in the top third are followed by -0.97 % (t -0.86). Within wide days the rank correlation of close location with the 2-day excess return is -0.22 (p 0.015, 119 cases).
- **F4:** Wide days that closed in the lower half of their range were followed by +2.79 % in 2021 (27 cases) and +5.07 % in 2020 (12 cases), but by -4.03 % in 2019 (6 cases). In the 2×2 split, wide low-close days give +2.45 % (t 1.74, 47 cases) and wide high-close days 0.00 % (64 cases).
- **F5:** The day's volume ratio carries the same information as its range ratio (correlation of their logs 0.79). Its lowest fifth is followed by -3.44 % over 2 days (t -2.76, 45 cases). In the joint 2-day regression neither variable is separately significant (log volume ratio t 1.28, log range ratio t 0.79), so volume is not a separate pattern.
- **F6:** The book's best 5 % of position-days came after wider days than its worst 5 % (mean range ratio 2.24 against 1.80). They also came after days that had closed lower in their range (close location 0.54 against 0.69) and had fallen rather than risen (mean 1-day return -1.5 % against +3.3 %). This matches F3.
- **F7:** No weekday (largest |t| 1.49), coin (largest |t| 1.10) or year (largest |t| 1.61) stands apart on its own in the regime's 1- or 2-day excess returns. The explore half holds only 556 choppy calm bars on 5 coins, and many angles were read, so only F1 to F3 clear the bar, and F3 only narrowly.

## Ideas
- `103-02.g1.d1.b1.g1_calm-chop-wide-day-five-days` (from F1, F2): In a choppy, calm market, the next 5 days' return grows with how much wider the day's high-to-low range is than the coin's average daily range of the past 20 days, whichever way the day closed; the widest days come before the strongest 5 days.
- `103-02.g1.d1.b1.g2_calm-chop-wide-low-close` (from F3, F4, F6): In a choppy, calm market, after a day whose high-to-low range is wide against the coin's average daily range of the past 20 days, the next 2 days' rise grows with how low in that range the day closed, so the widest days that closed nearest their low come before the strongest rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

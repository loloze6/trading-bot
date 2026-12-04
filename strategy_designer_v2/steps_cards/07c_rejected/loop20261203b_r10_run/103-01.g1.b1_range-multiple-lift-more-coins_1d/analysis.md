---
line: 7.c no effect
backtest: 103-01.g1.b1_range-multiple-lift-more-coins_1d
idea tested: 103-01.g1.b1_range-multiple-lift-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3918 USD
---
## Findings
- **F1:** In choppy calm markets the day's range as a multiple of its 20-day average does not predict the next days' excess return at any horizon tested, on the non-overlapping grid: slope t +0.80 at 1 day (365 cases), -0.08 at 3 days (120), +0.28 at 5 days (72) and -0.16 at 10 days (35). This agrees with step 5's t of +0.77 over 454 cases.
- **F2:** The 5-day result is not graded across the scale. By range-multiple quartile (mean multiple 0.55, 0.77, 1.06, 2.18), the excess return is -1.25 %, -3.21 %, -4.03 % and +0.14 %, 18 cases each. The middle days do worst, the narrowest do better than average-width days, and only the widest quartile is barely positive. The 1-day quartiles show the same shape: -0.27 %, -0.54 %, -0.97 %, +0.12 %, about 91 cases each.
- **F3:** Other ways of reading the range do no better. The 3- and 5-day top-minus-bottom-third differences are +1.24 % and +1.73 %, with Welch t of 0.60 and 0.71. Distance from the median multiple has t 1.02 at 1 day and 0.20 at 5 days. The range against the past 90 days' average has t at most 0.44, a 20-day versus 90-day range compression has t at most 0.65, and the widest day of the last 3 has t at most 0.40.
- **F4:** What the market did instead in choppy calm was drift below the coins' normal return regardless of the range. The mean 5-day excess is -2.09 % over 72 cases, and the mean excess is -0.42 % at 1 day, -0.87 % at 3 days and -3.54 % at 10 days. Narrow up days were weakest: -5.49 % excess over 5 days, 12 cases. Narrow down days were the least weak: -0.60 %, 24 cases.
- **F5:** The day's direction does not carry the move either. The slope of the excess return on the day's own return has t of -1.11, -0.54, +0.68 and +0.80 at 1, 3, 5 and 10 days.
- **F6:** The range effect is absent in every other regime too, so the test did not miss it by looking in the wrong market. The 5-day slope t is between -1.02 (rising agitated, 211 cases) and +0.88 (choppy unknown, 25 cases).
- **F7:** Where it shows, it does not hold across coins or years. The 5-day correlation of range multiple with excess return is +0.23 for BTC (26 cases), -0.12 for LTC (34) and +0.12 for ZEC (8). By year it swings from -0.56 in 2016 to +0.43 in 2019 and +0.06 in 2021.

## Ideas
- No ideas: In choppy calm markets the day's range against its usual swing shows no graded link to the next days' return at any horizon from 1 to 10 days, in any regime, on either direction of the day, or consistently across coins or years (F1–F7), so the theme's effect is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

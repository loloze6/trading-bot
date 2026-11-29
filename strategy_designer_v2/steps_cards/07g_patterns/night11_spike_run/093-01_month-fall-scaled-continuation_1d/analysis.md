---
line: 7.g patterns
backtest: 093-01_month-fall-scaled-continuation_1d
idea tested: 093-01_month-fall-scaled-continuation
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3899 USD
---
## Findings
- **F1:** The tested grading is absent in the bars: across 30-day depth bins (30-day log return over sd20·√30), moderate falls show excess 3-day returns of -0.87 % (t -1.74, n 408) at -1.5 to -0.75 and -0.73 % (t -2.17, n 570) at -0.75 to 0, but deeper falls show -0.14 % (t -0.19, n 144) at -2.5 to -1.5 and +9.4 % (t 1.10, n 13) below -2.5, so the effect does not grow with depth.
- **F2:** The depth slope is not stable across windows: on all bars it is +0.56 % per unit of depth (day-clustered t 1.21, 2174 cases on 565 days), and its sign is positive in only 39 % of windows (7 of 18), with every per-window t below 1.6 in absolute value.
- **F3:** By a rough profile split (60-day trend and the 30-day against 60-day swing ratio), the depth slope reaches t 2.47 in rising agitated bars (n 293) and t 2.02 in choppy agitated bars (n 123), but it is -2.31 % (t -1.05, n 230) in falling agitated bars, where the brief's situation lives; with 7 groups tested, none passes a multiple-test bar of about 2.7.
- **F4:** Other bar features give no slope that stands out on the 3-day excess return (day-clustered t): the 5-day scaled return 1.39, the last day's scaled return 0.67, the range over sd20 1.73, and the close-to-open body 0.69, all on about 2,400 to 2,900 cases.
- **F5:** Wide-range days (top range quintile) are followed by +1.81 % excess (t 2.14, n 479), but by body this is not monotone: +0.83 % (t 1.00), +2.85 % (t 2.18), -1.18 % (t -1.32) and +5.70 % (t 1.79) from the most negative to the most positive body, so it is not a graded pattern.
- **F6:** The grid bars of Sundays are followed by -1.74 % excess over 3 days (t -3.12, n 403), negative in 5 of 6 years (2018 -4.55 %, 2021 -2.04 %, 2017 +1.58 %); it is the most extreme of about 40 cells examined, and a weekday is an on-off condition, not a graded situation.
- **F7:** The book lost on most coins against their own drift. LTC averaged -0.038 % a day against the coin's +0.32 %, DOGE -0.031 % against +1.43 %, and XRP -0.019 % against +0.12 %. The idea's total move (-0.26 % per case) is only -0.8 times the 0.32 % cost of a trade, so a short on it cannot pay.

## Ideas
- No ideas: Across depth, last-day, 5-day, range, body, close-location, profile, weekday and year angles (about 40 cells), the patterns that reach t 2 to 3 are not graded (F5, F6), do not hold across windows (F2), or do not stand out once the number of angles is counted (F3, F4). None is a finding strong enough to carry a new idea.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

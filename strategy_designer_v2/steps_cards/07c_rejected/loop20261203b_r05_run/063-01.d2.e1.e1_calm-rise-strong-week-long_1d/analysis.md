---
line: 7.c no effect
backtest: 063-01.d2.e1.e1_calm-rise-strong-week-long_1d
idea tested: 063-01.d2.e1.e1_calm-rise-strong-week-long
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3815 USD
---
## Findings
- **F1:** Inside rising calm, the tested signal works only in its top quartile: on the 10-day grid, cases in the top quartile of the 5-day rise in 30-day swings earn +9.48 % beyond drift, against -1.85 %, +2.11 % and -1.22 % in the other three quartiles (73 cases); on the 5-day grid the same pattern gives +5.98 % against +0.45 %, +0.28 % and -0.96 % (149 cases).
- **F2:** The swing-scaled week rise read directly predicts better than the plan's forecast, which re-standardises it against its own past 60 values. At 10 days, its day-clustered slope t is 1.95 on all rising calm cases (73 cases, 42 days) and 2.11 on positive weeks (39 cases, 26 days). The forecast's t is 1.11 on positive values (54 cases) and 1.07 on all values (94 cases), even though the two correlate at 0.87 to 0.91.
- **F3:** XRP carries much of the week-rise effect. Without XRP, the clustered t falls to 1.15 at 10 days (67 cases) and 0.81 at 5 days (136 cases). XRP alone gives a slope t of 6.91 at 5 days on 13 cases.
- **F4:** The one-day version of the brief holds up better without XRP. In rising calm, the next-5-day excess return rises with the day's return in 30-day swings, with clustered t 1.92 (149 cases, 85 days) and 1.80 without XRP (136 cases). The top tercile earns +3.84 % against -0.88 % in the bottom tercile, on a 5-day drift of +2.51 %.
- **F5:** The effect is not specific to calm markets. The top-quartile week rise earns +8.91 % beyond drift over 10 days in rising agitated markets (103 cases) and +9.07 % in all rising markets (204 cases). It earns only +1.88 % outside rising markets (210 cases).
- **F6:** The effect is uneven across years. In 2020, rising calm top-half week rises beat bottom-half ones by 6.3 points over 10 days (38 cases, correlation 0.41). In 2016, 2019 and 2021 the gap is zero or negative (correlations -0.12 to 0.06, 8 to 18 cases each).

## Ideas
- `063-01.d2.e1.e1.c1_calm-rise-big-day-continues` (from F4, F1): In a rising, calm market, the larger a coin's one-day rise against its usual daily swing (the standard deviation of its daily returns over the past 30 days), the larger its rise over the next 5 days, beyond the coin's normal drift.
- `063-01.d2.e1.e1.c2_strongest-calm-weeks-continue` (from F1, F2, F3): In a rising, calm market, the larger a coin's rise over the last 5 days against its usual daily swing (the standard deviation of its daily returns over the past 30 days, scaled to 5 days), the larger its rise over the next 10 days, beyond the coin's normal drift, growing faster than the rise itself so that the strongest weeks carry most of the move.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

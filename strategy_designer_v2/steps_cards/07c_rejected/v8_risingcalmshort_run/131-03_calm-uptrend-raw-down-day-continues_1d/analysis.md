---
line: 7.c no effect
backtest: 131-03_calm-uptrend-raw-down-day-continues_1d
idea tested: 131-03_calm-uptrend-raw-down-day-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5899 USD
---
## Findings
- **F1:** The tested relation is absent. The pooled slope of the 7-day excess return on the forecast is +0.082, with t 0.82, over 411 grid cases in rising calm (182 of them down days). The idea's unusual move is -0.12 % per case (t -0.19 over 294 days), which is -0.011 of the coin's usual 14.20 % weekly move. The -1.14 % total move is almost all the coins' normal drift, which ran 1.02 % a week against the short.
- **F2:** The book paid that drift. Its Sharpe was -0.89 and holding's was about +0.92, a difference of -1.81. It returned -51.1 % a year over 3.96 years, held a position on 91 % of the regime's days, and averaged -16.13 bps a day while in a position.
- **F3:** Falls are not graded into continuation over 7 days. By raw day-return quintile, only the largest falls (mean -5.24 %) were followed by a negative 7-day excess of -3.33 % (t -1.91, 29 cases). The next quintile (mean -1.02 %) was followed by +3.44 % (t 1.33). Among down days, the terciles ran -3.16 %, +2.02 % and +2.81 % from the largest fall to the smallest, so the move does not grow with the fall.
- **F4:** Over the shorter span the market did the opposite of the idea after down days. Over the next 3 days, down days were followed by a mean excess of +1.17 % (t 1.67, 145 cases). The swing-scaled slope over 3 days on all days was -0.52 (t -2.20, 278 cases), and on down days alone its t averaged -1.03 across the 3 grid offsets (range -1.40 to -0.77). In short, falls in a calm uptrend were bought back, not extended.
- **F5:** On the short side, what the data shows is strong up days partly given back over the next 2 to 3 days.

## Ideas
- `131-03.c1_calm-uptrend-up-day-giveback` (from F5, F4, F1): In a rising calm market, the larger a coin's one-day percentage rise, the larger its fall against its usual drift over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

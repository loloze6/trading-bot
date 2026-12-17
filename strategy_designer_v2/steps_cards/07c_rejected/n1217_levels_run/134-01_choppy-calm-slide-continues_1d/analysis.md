---
line: 7.c no effect
backtest: 134-01_choppy-calm-slide-continues_1d
idea tested: 134-01_choppy-calm-slide-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5428 USD
---
## Findings
- **F1:** Over the full test, the plan's 10-day horizon shows no continuation: the short cases' unusual move is +0.83 % per case (t 0.80, 176 cases on 140 days, 0.060 of a usual 16.70 % move), and the coins' upward drift of 0.85 % per 10 days leaves a total move of -0.02 %, which is -0.1 times the 0.33 % cost of a trade; the book loses money (Sharpe -0.35, -14.5 % a year over 4.17 years).
- **F2:** In the explore half, the slide does continue in choppy calm, but it builds slowly. On the 10-day grid, choppy-calm bars with a negative 20-day return show an unusual move of +0.74 % at 1 day (t 0.87), -0.92 % at 5 days (t -0.65), -3.88 % at 10 days (t -2.14) and -7.47 % at 20 days (t -2.70), with 28 to 34 cases. The 10-day horizon catches only half of the move, and the explore-half 10-day result did not hold over the full sample (F1).
- **F3:** Measured on the strategy's own cases in the explore half, the move also grows with the horizon: -0.37 % at 5 days (t -0.29), -2.68 % at 10 days (t -1.43) and -5.12 % at 20 days (t -1.64), on 36 to 43 cases spread over 32 to 39 days.
- **F4:** The depth of the slide does not grade the move, so it says little about a larger seller. Choppy-calm 20-day-return quintiles at -20 %, -4.7 %, +5.0 %, +20 % and +36 % are followed over 10 days by -5.3 %, -2.4 %, -3.8 %, +6.2 % and -2.5 %. The slope of the 10-day move on the 20-day return is 0.056 (t 0.78, 71 grid bars), and every choppy-calm grid bar together falls -2.23 % over 10 days and -3.54 % over 20 days (t -1.30 and -1.29). Part of the effect therefore belongs to the regime, not to the slide.
- **F5:** The brief's contrast with agitated markets points the predicted way but is weak. Choppy-agitated slides are followed by +2.35 % over 10 days and +9.29 % over 20 days (t 0.39 and 0.84, 22 cases). The same calm-continues / agitated-rebounds split appears off the theme: falling calm slides -4.43 % (t -3.31, n 75) against falling agitated slides +7.12 % (t 2.10, n 27).
- **F6:** The continuation is concentrated. Among the explore-half cases, LTC carries 19 of 39 (-4.29 % over 10 days, t -2.41), and 2018 gives -9.57 % (t -2.17). Window w18, with 15 slide grid bars, shows -0.57 % (t -0.13). A coin whose 60-day return is also negative falls -8.65 % over 20 days (t -3.59), but on only 12 cases spread over 8 days.

## Ideas
- `134-01.c1_choppy-calm-slide-20-days` (from F2, F3, F1): In a choppy, calm market, a coin whose 20-day return is negative keeps falling over the next 20 days, and the deeper that 20-day fall, the larger the further fall.
- `134-01.c2_choppy-calm-long-slide-continues` (from F6, F2, F4): In a choppy, calm market, a coin whose 60-day return is negative keeps falling over the next 20 days, and the deeper that 60-day fall, the larger the further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

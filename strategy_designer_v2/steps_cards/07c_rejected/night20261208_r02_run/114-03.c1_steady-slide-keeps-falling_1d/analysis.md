---
line: 7.c no effect
backtest: 114-03.c1_steady-slide-keeps-falling_1d
idea tested: 114-03.c1_steady-slide-keeps-falling
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4104 USD
---
## Findings
- **F1:** The tested grading reverses in agitated 28-day falls. Over the next 14 days, the steadiest third of slides moved +1.96 % against the coin's drift, the middle third -0.88 %, and the jumpiest third -3.87 % (27 cases each). The day-clustered slope of the 14-day excess return on steadiness is +0.197 (t +0.64, 81 cases, 37 days) and stays positive at 28 days (+0.334, t +0.35). Steadier falls are followed by relative rises, not by more falling.
- **F2:** What does carry on in agitated falls is the size of the fall, not its smoothness. The deepest quarter of 28-day falls (mean -39.9 %) went on to -9.33 % against drift over 14 days, while the other three quarters (mean -3.5 % to -22.9 %) went +0.79 % to +2.65 %. The clustered slope of the excess return on the 28-day return is +0.360 at 14 days (t 1.81, 81 cases, 37 days) and +0.907 at 28 days (t 2.05, 43 cases, 20 days).
- **F3:** The steady-slide short earned nothing on average. Agitated falls had a mean 14-day excess return of -0.93 % (day-clustered t -0.27, 81 cases); step 5 found an unusual move of -0.22 % (t -0.17, 265 days) against a 0.30 % trade cost. The book lost -21.8 % a year (Sharpe -0.66).
- **F4:** Agitated falls split by trend. In a falling trend they rebounded +5.66 % against drift over 14 days (25 cases), while in choppy and rising trends they kept falling (-3.88 % and -3.87 %, 26 and 30 cases). Across the explore windows the sign was unstable (w1-9 +2.09 %, 16 cases; w10-18 -1.68 %, 65 cases).
- **F5:** In agitated markets, rises carried on but were not graded. 28-day rises were followed by +3.51 % against drift over 7 days (clustered t 1.95, 222 cases, 110 days) and +5.49 % over 14 days (t 1.32, 99 cases). The jumpiest third (+6.49 %) did no worse than the steadiest third (+5.24 %), and the slope on the size of the rise was -0.047 (t -0.43). In calm markets, rises reversed (-5.17 % over 14 days, t -1.40, 103 cases).

## Ideas
- `114-03.c1.c1_deep-agitated-falls-continue` (from F2, F3): In an agitated market, the deeper a coin's 28-day fall, the more it keeps falling over the next 14 days.
- `114-03.c1.c2_jumpy-agitated-falls-continue` (from F1, F3): In an agitated market, the larger the share of a coin's 28-day fall carried by its few biggest down days, the more it keeps falling over the next 14 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

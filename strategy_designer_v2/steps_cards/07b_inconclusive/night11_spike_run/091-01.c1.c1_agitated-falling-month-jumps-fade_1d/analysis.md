---
line: 7.b inconclusive
backtest: 091-01.c1.c1_agitated-falling-month-jumps-fade_1d
idea tested: 091-01.c1.c1_agitated-falling-month-jumps-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2178 USD
---
## Findings
- **F1:** In the explore half, the tested situation's up days were given back over 3 days, while up days outside it were not: +2.18 % short-direction excess (t 2.47, 273 cases on 155 days) against −0.16 % (t −0.41, 1,129 cases on 669 days) for the coins' other up days, so the effect is on the side the idea predicts.
- **F2:** Over all windows, step 5's result is on the predicted side but short of the bar: +0.61 % per case over 3 days (t 1.49, 1,210 cases on 520 days), 0.069 of a usual move. Only 4 of the brief's 12 coins (BCH, LTC, XMR, XRP) ran in the explore windows, so the test used little of the data available.
- **F3:** The effect points the same way across coins and years. All four coins give a positive 3-day give-back, from +1.41 % (XMR, t 1.31, 62 days) to +3.69 % (XRP, t 2.64, 61 days). Five of six years are positive; 2017 is the exception at −2.38 % (t −1.47, 14 days).
- **F4:** The give-back is front-loaded and fades in certainty with the horizon. It is +1.84 % after 1 day (t 3.91, 156 days), +2.04 % after 2 days (t 2.94), +2.18 % after 3 days (t 2.47), +1.64 % after 5 days (t 1.61) and +2.29 % after 7 days (t 1.85). Most of the evidence sits in the first day, and the later days add noise more than give-back.
- **F5:** Inside the cases, the give-back does not grow with the rise's size in usual moves. Across the four quartiles of the rise (smallest first) the 3-day give-back is +2.35 %, +1.13 %, +0.91 % and +2.10 %. The slope on the rise's size is 0.0016 with p 0.88, so the effect separates the situation from other up days but is not clearly graded within it.
- **F6:** Measured without the agitated condition, up days in falling months show a similar U-shape across the four quartiles of the rise: +1.60 % (t 1.76), +0.52 %, +0.66 % and +1.55 % (t 1.95). The agitated condition does not concentrate the effect visibly.

## Ideas
- `091-01.c1.c1.b1_falling-month-jumps-fade-wider` (from F1, F2, F3): In a coin that has fallen over the past 30 days, in an agitated market, the larger a one-day rise is against its usual daily move (its daily return over the standard deviation of its daily returns over the past 30 days), the more the coin falls over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

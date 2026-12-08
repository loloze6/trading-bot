---
line: 7.c no effect
backtest: 114-01_young-fall-keeps-falling_1d
idea tested: 114-01_young-fall-keeps-falling
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5293 USD
---
## Findings
- **F1:** The tested effect is absent in the explore half: on the 20-day grid of falling-regime bars, the age of the falling state does not rank the coin's next moves (Spearman rho -0.060, p 0.62, 70 cases at 20 days; rho -0.102 at 5 days, +0.019 at 10 days, -0.073 at 40 days), and the age buckets show no order (20-day excess return -2.1 % for 0-30 days, +5.1 % for 30-60, -6.5 % for 60-100, +10.0 % for 100-160, -10.7 % for 160-250, +2.6 % for over 250, every bucket with |t| under 1.4).
- **F2:** Young falling states (under 60 days old) did the opposite of what the idea says: they rose slightly more than older ones. Their excess return was +3.2 % over 20 days (t 0.68, 27 cases) against -0.85 % for older states (t -0.22, 43 cases); +1.3 % over 10 days (t 0.72, 61) against -0.24 %; and +0.78 % over 5 days (t 1.00, 126) against +0.01 %. The 30-60-day bucket rose +10.2 % in total over 20 days (25 cases). This matches the step-5 size: an unusual move of +0.94 % (t 0.54) against the idea.
- **F3:** The brief's second claim, that rebounds in young declines are given back, does show. In falling states under 60 days old, the 20-day excess return falls as the past 5-day return rises (slope -1.65, t -4.29, 24 cases) and as the past 10-day return rises (slope -0.83, t -1.87). In older states the same slope is flat (+0.09, t 0.27, 35 cases; +0.09, t 0.38 on the 10-day return).
- **F4:** Inside young states, the give-back builds with the horizon. The slope of the excess return on the past 5-day return is +0.03 (t 0.37, 123 cases) at 5 days, -0.37 (t -1.69, 58 cases) at 10 days and -1.65 (t -4.29) at 20 days. On the 20-day grid, young cases after a 5-day rise had a 10-day excess return of -3.3 % (12 cases), against +7.3 % after a 5-day fall (16 cases); older cases showed +2.1 % against +1.8 %.
- **F5:** The falling regime as a whole carried no drift to trade. Its mean 20-day excess return was +0.72 % (t 0.24, 83 cases), and the book lost money (Sharpe -0.274, yearly return -3.4 %, Calmar -0.087). The only other clear pattern was short-term follow-through over 5 days after the strongest 10-day rises (top quartile +2.5 %, t 2.19, 68 cases), which held in calm states (slope +0.106, t 1.64) and turned into give-back in agitated ones at 20 days (slope on the 10-day return -0.76, t -2.00, 19 cases).

## Ideas
- `114-01.c1_young-decline-bounces-given-back` (from F3, F4, F1): In a falling market, during the first weeks after the coin's falling state began, the larger its rise over the past 5 days, the larger its fall over the next 20 days; the younger the falling state, the stronger this give-back.
- `114-01.c2_young-declines-rebound` (from F2, F1): In a falling market, the fewer days since the coin's falling state began, the larger its rise over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

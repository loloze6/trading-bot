---
line: 7.c no effect
backtest: 091-01.c2.g1.b1_agitated-up-day-fade-more-coins_1d
idea tested: 091-01.c2.g1.b1_agitated-up-day-fade-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4197 USD
---
## Findings
- **F1:** The tested book has no effect: on the full record the short's next-day unusual move is +0.10 % (t 0.78, 3,296 cases on 1,172 days), the size is +0.09 % per case (t 0.57, 815 days, strength 0.016) and the total move is +0.00 % against a 0.32 % trade cost. On the explore half (BCH, LTC, XMR, XRP, w1–w18) the same situation, an up day with the 60-day return below −10 %, is followed by a next-day unusual move of −0.58 % on the long side (342 cases, ordinary t −2.46, t with one day's cases taken together −1.95 on 216 days), so a short gains about 0.58 % here.
- **F2:** The give-back depends on how far the coin fell over the past 30 days, not on the 60-day profile alone. By tercile of the 30-day return, the next-day unusual move is −0.90 % at a mean 30-day return of −35 % (114 cases, 87 days, t_day −1.62), −0.78 % at −16 % (114 cases, 78 days, t_day −1.84), and −0.06 % when the 30-day return is already +11 % (114 cases, 74 days, t_day −0.12).
- **F3:** The give-back is a falling-market effect. Up days outside the falling profile are followed by +0.27 % (702 cases, 368 days, t_day 0.83), against −0.58 % inside it. Falling down days are followed by +0.23 % (t 0.95, 364 cases).
- **F4:** The give-back lasts one day and is then partly taken back, so the plan's 1-day horizon was the right one and the brief's "over several days" is not in the data. After falling up days the raw returns are −0.24 % on day 1 (t −1.03, 342 cases), +0.32 % on day 2 (t 1.33) and +0.38 % on day 3 (t 1.71). The unusual move is −0.63 % at 2 days (t −1.37, 176 cases), −0.51 % at 3 days (t −0.85, 140 cases) and +1.44 % at 5 days (t 1.17, 58 cases).
- **F5:** The brief's grading by the size of the rise is absent:
- **F6:** On the explore half, the recorded agitation does grade the move, but this is not supported on the full record (step 5: top minus bottom fifth +0.35 %, Welch t 1.32). In the explore half the next-day unusual move is −0.00 % in the calmest fifth and −1.35 % and −1.36 % in the two most agitated fifths (t_day −2.37 and −1.91, about 69 cases each).
- **F7:** The explore-half give-back is not one coin or one year:

## Ideas
- `091-01.c2.g1.b1.c1_deep-month-fall-up-day-fade` (from F2, F3, F1, F4, F7): In a falling market, the deeper a coin's fall over the past 30 days, the more a one-day rise is given back over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

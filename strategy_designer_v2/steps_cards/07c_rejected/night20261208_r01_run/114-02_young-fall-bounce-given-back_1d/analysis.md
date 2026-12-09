---
line: 7.c no effect
backtest: 114-02_young-fall-bounce-given-back_1d
idea tested: 114-02_young-fall-bounce-given-back
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3979 USD
---
## Findings
- **F1:** The tested idea showed no effect: the main score was -0.0021 with t -0.11 on 444 cases over 144 days. Its size was an unusual move of +0.04 % per case over 10 days (t 0.05, 420 days), a strength of 0.001 of the coin's usual 14.97 % move. The total move was -0.92 %, which is 3.1 times the 0.30 % cost of a trade in the losing direction.
- **F2:** In the falling regime, bounces were not given back over the next 10 days. After a 5-day rise the coin's 10-day return beat its normal drift by -0.32 % (78 cases, t -0.17), and it closed higher in 60 % of cases. After a 5-day fall the gap was -0.40 % (83 cases, t -0.14), so a prior rise made no difference.
- **F3:** Age in the falling state worked the opposite way to the theory. On falling states whose start lies inside the window, the 10-day return beyond the normal drift was:
- **F4:** Older falling states, 41-80 days, kept falling across horizons, all cases counted:
- **F5:** Young falling states (30 days or less) rose 4.8 % over 10 days after a deep 20-day fall and 4.1 % after a shallow one (+2.0 % and +1.3 % beyond the normal drift, 29 and 23 cases). Older states returned -1.2 % and -2.5 % beyond the normal drift (11 and 18 cases).
- **F6:** The falling-regime 10-day result changed sign by year: -5.7 % beyond the normal drift in 2018 (43 cases, t -2.02) and +5.7 % in 2020 (32 cases, t 1.81). Young-state rebounds were largest when the coin was agitated: +3.6 % (24 cases), against -0.5 % when calm (25 cases).

## Ideas
- `114-02.c1_young-decline-rebounds` (from F2, F3, F5): In a falling market, the fewer days since the coin's falling state began, the larger its rise over the next 10 days: young declines rebound, as the selling was done in the break that started the fall.
- `114-02.c2_aged-decline-keeps-sliding` (from F3, F4): In a falling market, the more days since the coin's falling state began, the larger its fall over the next 20 days: the decline gains push as the falling state ages.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

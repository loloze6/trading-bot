---
line: 7.c no effect
backtest: 134-01_calm-failed-rebound-slide_1d
idea tested: 134-01_calm-failed-rebound-slide
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4285 USD
---
## Findings
- **F1:** In calm markets, after a sharp one-day fall (at least 2 usual daily moves), the coins whose close two days later sat below the fall day's close returned -9.5 % against their normal 10-day drift (19 independent cases, 15 days, t -2.82, 79 % negative). Those that had rebounded returned -1.5 % (24 cases, t -0.48). Slide minus rebound is -8.0 % (Welch t -2.36). The failed-rebound effect is there at the idea's own horizon.
- **F2:** The grading runs across the whole two-day reaction, not inside the slides. Over all 43 calm sharp falls, the slope of the 10-day excess return on the two-day move in usual daily moves is +0.031 per unit (t 2.29 by day; correlation 0.39). By quartile of that move, from deepest slide to strongest rebound, the excess is -11.7 %, -5.0 %, -7.5 % and +3.9 %. Inside the slides alone the slope is -0.016 (t -0.60, 19 cases), so a deeper slide does not bring a larger fall.
- **F3:** The test measured the idea where it does not show. The forecast was cut to 0 on every rebound and standardised over 60 bars, so the main regression mostly read the grading inside slides (F2: none). The recorded forecast's slope on the 10-day excess is t 1.47 against t 2.29 for the raw two-day move. Its correlation with the raw move is 0.83.
- **F4:** A two-day slide with no sharp fall before it, in calm markets, shows no grading. The 10-day excess by tercile of the slide (deepest to shallowest) is -2.1 %, -4.5 % and -2.0 % (t -1.04, -2.48, -1.23; 190 cases). Every calm bar together is -2.0 % (t -1.53, 252 cases). The sharp fall followed by a slide (-9.5 %) is about 7.5 points below the calm baseline.
- **F5:** The fall's own size does not grade the later move. In calm markets, the correlation of the fall in usual daily moves with the 10-day excess is 0.03. By fall tercile the excess is -4.3 %, -2.3 % and -8.5 %, from largest to smallest fall.
- **F6:** In agitated markets the market does the opposite. Ten days from the sharp fall day the excess is +10.0 % (17 cases, t 2.72, 24 % negative). Ten days from two days later, after a rebound, it is +10.7 % (14 cases, t 1.72).
- **F7:** The calm decline after sharp falls is carried by LTC and by falling-trend periods:

## Ideas
- `134-01.c1_calm-sharp-fall-weak-reaction` (from F1, F2, F3, F4): In a calm market, after a one-day fall that is sharp against the coin's usual daily move, the weaker the coin's two-day reaction is, from a strong rebound down to a further slide below the fall day's close and measured in usual daily moves, the larger the coin's fall over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

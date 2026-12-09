---
line: 7.c no effect
backtest: 114-03.g1.b2_aged-calm-downtrend-slides_1d
idea tested: 114-03.g1.b2_aged-calm-downtrend-slides
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3805 USD
---
## Findings
- **F1:** Inside falling calm, the measured age of the falling state does predict a larger fall, against the test's verdict: on cases whose state began inside the window (so its age is known), the 10-day excess return falls by -0.103 % per extra day of age (t -2.07, 57 cases). By age band, it runs from -0.53 % at ages up to 35 days (19 cases) to -8.52 % at 70 to 100 days (t -2.96, 12 cases).
- **F2:** The test missed this because its forecast did not track the age. The standardised forecast's size against the 10-day excess return gives a slope of the wrong sign (+0.00192, t +0.73, 136 cases). Also, 79 of the 136 falling-calm 10-day cases have a state that began before the window's first bar, so their age is unknown; their mean excess is +0.04 % (t 0.02).
- **F3:** The ageing effect is stronger over 20 days. In falling calm, the 20-day slope on age is -0.255 % per day (t -2.29, 26 cases). Excess 20-day returns are -10.2 % at ages 50 to 70 days (t -3.27, 4 cases) and -15.9 % at 70 to 100 days (t -3.85, 6 cases), against -1.2 % at ages up to 35 days (8 cases). The 5-day slope points the same way (-0.045 % per day, t -1.90, 119 cases).
- **F4:** In falling agitated the market did the opposite: older falling states rebound. The 10-day excess return is -1.25 % at ages up to 35 days (17 cases), +12.75 % at 35 to 50 days (t 2.20, 10 cases) and +10.9 % at 50 to 70 days (7 cases). The 5-day slope on age is +0.188 % per day (t 2.47, 73 cases), and the 10-day slope is +0.396 % per day (t 1.98, 35 cases).
- **F5:** Rebounds inside falling calm are not given back; the last 3 days' move continues. The 5-day excess return rises with the 3-day return (slope 0.425, t 5.02, 258 cases), and also at 10 days (slope 0.351, t 2.02, 127 cases) and 20 days (slope 0.742, t 2.24, 59 cases).
- **F6:** The falling-calm 10-day effect is uneven across years and coins:
- **F7:** The idea's size is too small to trade as tested. The unusual move is -0.19 % per case (t -0.15), against a cost of 0.30 % a trade. The total move is -1.34 %, of which -1.15 % is the coin's normal drift. A larger move needs the state's true age and a longer horizon (F1, F3).

## Ideas
- `114-03.g1.b2.c1_aged-calm-decline-slides-further` (from F1, F2, F3, F7): In a falling, calm market, the more days the coin's close has stayed below its 200-day mean, the larger its fall over the next 20 days.
- `114-03.g1.b2.c2_aged-agitated-decline-rebounds` (from F4): In a falling, agitated market, the more days the coin's close has stayed below its 200-day mean, the larger its rise over the next 10 days.
- `114-03.g1.b2.c3_calm-decline-short-term-continuation` (from F5): In a falling, calm market, the larger the coin's 3-day return, the further it moves the same way over the next 5 days: a rebound keeps rising and a drop keeps falling.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

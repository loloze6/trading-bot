---
line: 7.e profitable but not proven
backtest: 077-02_falling-agitated-deep-close-rebound_1d
idea tested: 077-02_falling-agitated-deep-close-rebound
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5313 USD
---
## Findings
- **F1:** Much of the book's gain comes from the market's own rise in its regime. On falling agitated coin-days the coins themselves rose 57.8 bps a day, against 31.6 bps on all their days (t 2.95). Of the book's summed in-regime gain of 0.833, 0.459 is the held position times the coin's mean daily return, leaving 0.374 for timing.
- **F2:** The tested depth below the 20-day high is not graded where the plan measured it. On the 3-day grid the slope of excess return on the forecast has t −0.94 (150 cases). The lowest forecast quintile earns +2.52 % excess (t 2.01) and the highest +0.06 % (t 0.09). Depth recomputed on its own has slope t 0.02 at 1 day and −0.57 at 3 days.
- **F3:** What the book earns on is the day's own fall, followed by a one-day rebound. In the regime, days in the lowest quintile of the day's move (mean −4.86 %) are followed by +1.83 % the next day (t 4.15). They carry 0.562 of the book's 0.833 gain. The top quintile (+6.04 %) is followed by −0.24 %.
- **F4:** The rebound is graded and lasts one day only. Next-day excess return on the negated one-day return, scaled by the 20-day standard deviation of daily returns, has slope t 2.43 (379 grid cases), and on a low close in the day's range t 2.35. Both fade by 3 days (t 0.34 and 0.69) and turn negative by 5 days (t −1.55 and −1.75).
- **F5:** The rebound after the sharpest scaled one-day falls holds everywhere it was seen. The next day is positive in all 4 windows of the regime (71 to 328 bps) and on all 5 coins (170 to 319 bps).
- **F6:** Depth matters only on down days. On a down day, the next day's rise grows with the depth tercile: +118 bps (t 2.07), +152 bps (t 3.57), +240 bps (t 1.96). On an up day it is −5, +33 and +52 bps (t at most 1.38).
- **F7:** The gain is concentrated. The top 10 position-days give 0.455 of the 0.833 total. Window w17 gives 0.403, and all in-regime gain falls in 2019 to 2021.

## Ideas
- `077-02.e1_deep-down-day-close-rebounds` (from F3, F4, F6, F2): In a falling, agitated market, when a coin closes down on the day, the further that close sits below its highest high of the past 20 days, measured in its 20-day standard deviation of daily returns, the larger its rise over the next day.
- `077-02.e2_sharp-fall-next-day-rebound` (from F3, F4, F5): In a falling, agitated market, the larger a coin's one-day fall, measured in its 20-day standard deviation of daily returns, the larger its rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

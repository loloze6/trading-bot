---
line: 7.c no effect
backtest: 092-01_long-up-run-pause-continues_4h
idea tested: 092-01_long-up-run-pause-continues
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4096 USD
---
## Findings
- **F1:** Across all run-ending down bars (first case per 18-bar cell), the coin did slightly worse than usual over the next 3 days, not better: the unusual move was -0.33 % (t -1.07, 3259 cases). The step-5 verdict agrees: -0.09 % with t -0.47 over 7503 cases. The idea's level is not there.
- **F2:** The grading by run length is there; what sinks the level is the many short runs. Over 18 bars, runs of 1 bar gave -0.61 % (t -1.61, 1248 cases), 2 bars -0.66 % (893), 3 bars -0.08 % (501), 4-5 bars +0.32 % (443) and 6+ bars +0.99 % (t 1.22, 174). Regressing the standardised 18-bar move on both measures, run length carries it (coef 0.041, t 2.40) and the run's gain does not (coef -0.015, t -0.87), as the brief claims.
- **F3:** The length effect lives in a falling market (60-day return below -10 %). There, the correlation of run length with the 18-bar unusual move is 0.126 (t 3.19, 628 cases), against -0.02 in choppy (t -0.34, 254) and 0.04 in rising (t 1.18, 737).
- **F4:** In a falling market the move steps up with run length: runs of 1-2 bars were followed by -1.58 % (t -2.59, 440 cases), 3 bars by -1.05 % (90) and 4+ bars by +2.16 % (t 1.89, 98). In choppy markets runs of 1-2 bars also lost -1.39 % (t -1.87, 171).
- **F5:** The continuation does not reach 6 days. Over 36 bars, falling-market runs of 4+ bars gave -0.85 % (t -0.37, 45 cases), and all cases together gave -0.10 % (t -0.15, 1620).
- **F6:** Over one day (6 bars), the run's gain does sort the move: the weakest-gain quintile was followed by -0.41 % (t -2.92, 1887 cases), the second by -0.36 % (t -2.40), and the strongest by +0.51 % (t 1.92). Small-gain runs fade over the next day.
- **F7:** The long-run pause is not steady across coins or periods. Runs of 4+ bars over 18 bars were positive on 5 of 8 coins (BTC +0.70 %, ETH +0.80 %, ZEC +1.30 %, none with t above 1.3) and in 11 of 18 windows, with w12 (-1.76 %, t -2.27) and w18 (-2.44 %, t -2.02) clearly negative.

## Ideas
- `092-01.c1_falling-market-long-run-pause-continues` (from F2, F3, F4, F5): When an unbroken run of rising 4-hour bars ends with its first down bar in a falling market, the coin rises over the next three days, and the more rising bars the run lasted, the larger that rise.
- `092-01.c2_short-relief-bounce-resumes-falling` (from F2, F4): In a falling market, when a run of rising 4-hour bars ends with its first down bar, the coin falls over the next three days, and the fewer rising bars the run lasted, the larger that fall.
- `092-01.c3_shallow-up-run-fades-next-day` (from F6, F1): When an unbroken run of rising 4-hour bars ends with its first down bar, the coin falls over the next day, and the smaller the run's gain, the larger that fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 092-01.e1_calm-uptrend-run-pause-continues_4h
idea tested: 092-01.e1_calm-uptrend-run-pause-continues
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4597 USD
---
## Findings
- **F1:** The rise after the first down bar grows with the run's bar count inside the tested profile (rising, calm), but the series does not climb steadily. Runs of 1, 2, 3 and 4-5 bars give mean unusual 18-bar moves of -0.04 %, -0.06 %, +0.21 % and +0.83 %, with t from -0.1 to 1.4. Runs of 6-8 bars give +2.64 % (t 2.7, not day-pooled, 56 cases) and runs of 9+ bars fall back to +0.29 % (7 cases). With the trend and agitation recomputed and the t day-pooled, rising calm runs of 6+ bars give +1.12 % (t 0.69, 22 cases).
- **F2:** The longer-run edge in rising calm runs of 4+ bars rests on one year. 2020 gives +4.87 % (t 2.59, 19 cases), while 2021, the largest year, gives -0.09 % (t -0.08, 65 cases on 42 days). The 6+ bar runs split across coins with no common sign: ETH +2.93 % (8 cases), BTC +0.57 %, ZEC +1.21 %, XMR -0.55 %, ADA -4.25 %.
- **F3:** The run's gain scaled by the coin's swing does not grade the later move. Among runs of 4+ bars, its low, middle and high thirds give -0.13 %, +1.00 % (t 2.30) and +0.22 % (t 0.39). That is a middle bump, not a graded effect.
- **F4:** In falling markets (60-day return below -10 %), the first down bar after a 2-bar up run is followed by -1.48 % unusual over 18 bars (t -3.15, 277 cases); the day-pooled reading for the calm part is -1.52 % (t -1.94, 142 cases). It does not hold across years or coins. For short runs of 1-2 bars, 2019 gives -2.32 % (t -3.30) but 2020 gives +1.75 % (t 1.32), and ZEC gives +0.45 %. It is also the source brief's own falling-market fade, which the map already holds 11 short strategies for in falling calm.
- **F5:** The bars themselves show no pattern that stands out against the many angles looked at.
- **F6:** The book's profit is mostly the coins' own rise caught in a rising market, not the idea's timing.

## Ideas
- No ideas: The only long-run continuation (runs of 6-8 bars in rising calm, F1) rests on 2020 alone and on few cases split across coins with no common sign (F2). The run's gain does not grade the move (F3). The falling-market short-run fade (F4) changes sign between years and coins and is already held in the map's falling calm short cell. Hour, weekday, volatility level and the prior day's move show nothing beyond chance across the angles examined (F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

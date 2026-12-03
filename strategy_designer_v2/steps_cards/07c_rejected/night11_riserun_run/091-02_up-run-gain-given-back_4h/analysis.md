---
line: 7.c no effect
backtest: 091-02_up-run-gain-given-back_4h
idea tested: 091-02_up-run-gain-given-back
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4223 USD
---
## Findings
- **F1:** In the falling profile the fade after a run of rising 4h bars appears at shorter horizons than the plan's three days: the unusual move after a run bar is -0.56 % over 1 day (6 bars, t -2.54, 1402 cases on 679 days) and -0.87 % over 2 days (12 bars, t -2.05, 694 cases), but only -0.59 % over 3 days (18 bars, t -0.87, 499 cases), where the noise grows faster than the move.
- **F2:** Over 1 day the fade grows with the run's gain. The top quartile of run gain (in usual moves) is followed by -1.10 % (t -2.68, 301 cases), against -0.35 % for the bottom quartile (t -1.03). The slope on the gain is -0.17 % per usual move (t -1.63, 1314 cases). Over 3 days the quartiles go from +0.51 % to -2.01 %, but no quartile has a t above 1.6.
- **F3:** The graded fade belongs to the falling profile. On the recomputed 60-day trend, the 1-day slope on run gain is -0.31 % in falling markets (t -2.37, 837 cases) and -0.06 % in choppy ones (t -0.59), and it reverses to +0.11 % in rising ones (t +1.07).
- **F4:** The fade does not need an unbroken run. In falling markets, 3-bar rises with a down bar mixed in are followed by -0.64 % over 1 day (t -2.77, 1116 cases), as much as after runs of 3 or more rising bars (-0.56 %, t -1.37, 255 cases). Run length is not graded either: over 3 days, runs of 5 or more bars give +0.69 % against -1.48 % for 2 bars. This meets the brief's third falsifier, so the effect comes from the size of the gain, not from the unbroken run.
- **F5:** The 3-day null comes partly from early years. The 3-day unusual move after falling-market runs is positive in 2016 (+1.29 %), 2017 (+7.09 %, 12 cases) and 2020 (+0.97 %), and negative in 2018 (-1.41 %), 2019 (-1.65 %) and 2021 (-0.74 %).
- **F6:** The 1-day fade points the same way on every coin. The unusual move is negative on all 8 coins, strongest on DOGE (-2.03 %, t -3.39, 75 cases), ADA (-0.76 %, t -1.82) and ZEC (-0.53 %, t -1.64).
- **F7:** The 1-day unusual move of -0.56 % in the short direction is about 2.3 times the 0.24 % cost of a trade. The top-quartile -1.10 % is about 4.6 times that cost. The plan's 3-day horizon measured +0.33 % (t 1.16), only 1.4 times the cost.

## Ideas
- `091-02.c1_up-run-gain-fades-in-a-day` (from F1, F2, F3, F6, F7): In a falling market, the larger the total gain of an unbroken run of consecutive rising 4-hour bars, the larger the coin's fall over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

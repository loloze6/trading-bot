---
line: 7.b inconclusive
backtest: 107-02.b1_steady-rise-more-coins_1d
idea tested: 107-02.b1_steady-rise-more-coins
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3591 USD
---
## Findings
- **F1:** Step 5's slope is on the predicted side (slope +0.0035, t 1.80, 248 grid cases over 115 days), but the cases that actually signal show no unusual move: +0.10 % per case over 10 days (t 0.05, 73 days, 75 cases), only 0.008 of the coin's usual 15.20 % move, against a normal drift of +1.42 %.
- **F2:** The test already used every coin (19) and every fold (A to D) the daily data holds, so there is no further daily data to add.
- **F3:** In the explore half (60 rising-calm cases at 10 days), the forecast's slope is positive at every horizon: t 2.82 over 5 days (116 cases), t 3.44 over 10 days (60) and t 2.19 over 20 days (31). That the full test reads only t 1.80 at 10 days means the later windows point much more weakly.
- **F4:** Within rising calm, the gain sits in the steadiest third only, so it is not graded: its mean excess is +8.6 % (16 cases), against −0.2 % for the least steady third and −8.5 % for the middle third. The steadiest third is also the one with the large past rise (20-day return +23.5 % against about 0 % for the other two thirds).
- **F5:** Rising calm as a whole earns nothing extra over 10 days: mean excess −1.2 % (t −0.45, 60 cases). Within ETH, the one coin with enough cases (26), the steadiness slope is flat (t 0.3); by year it is 2020 t 1.63 and 2021 t 0.75. So no coin, period or side carries the effect clearly.
- **F6:** The brief's own measure of steadiness, the share of up days, does not predict the next 10 days in rising calm: slope t 1.22 (47 cases), and its coefficient shrinks from 0.33 to 0.06 once the 20-day rise is controlled for.

## Ideas
- No ideas: The slope leans the predicted way, but the signalled cases' unusual move is zero (F1) and the test already used all the daily data available (F2). The gain is not graded and sits in one third of cases that coincide with large past rises (F4); no coin, period or horizon shows it clearly (F3, F5), and the share of up days itself adds nothing beyond the trend (F6). So no amended idea on the theme has a clear part of the data to stand on.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

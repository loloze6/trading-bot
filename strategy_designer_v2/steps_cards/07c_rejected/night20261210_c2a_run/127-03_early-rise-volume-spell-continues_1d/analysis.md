---
line: 7.c no effect
backtest: 127-03_early-rise-volume-spell-continues_1d
idea tested: 127-03_early-rise-volume-spell-continues
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4204 USD
---
## Findings
- **F1:** Inside the tested situation the market did the opposite of the idea: on rising 5-day grid bars after a heavier-than-usual 5-day spell, the most stretched fifth (close 5.99 usual moves above its 20-day mean) was followed by a +9.96 % excess 5-day return and +14.2 % over 10 days, while the nearest two fifths (-2.04 and +0.22 moves) gave +0.87 % and -1.45 % over 5 days and -0.46 % and -5.26 % over 10 days.
- **F2:** The strategy's own forecast ranked the cases backwards: its highest quartile (mean forecast 14.3, close 0.23 moves below its mean, log volume ratio 0.68) was followed by -2.9 % excess over 5 days, and its lowest quartile (forecast 3.9, stretch 3.67, volume ratio 0.18) by +12.5 %, which is why the plan's slope came out at t -2.11 on 796 cases.
- **F3:** Heavier volume did not add to the rise: among the burst cases the two heaviest fifths of the volume ratio (0.58 and 1.00) were followed by +0.77 % and -1.02 % excess over 5 days, against +5.7 % and +9.6 % for the second and third fifths (slope on the volume ratio -0.057, t -1.13, 264 cases).
- **F4:** Over all rising grid bars, the further the close stood above its 20-day mean in its 20-day swing, the larger the excess return that followed: slope t 2.91 over 5 days (647 cases) and t 3.23 over 10 days (610 cases), still t 2.35 and t 2.54 without 2017; on the non-burst bars alone t 3.25 and t 3.03.
- **F5:** Heavy volume weakens this stretch continuation: in a joint fit on all rising grid bars the stretch carries t 3.79 and its product with the positive volume ratio t -2.24, the volume ratio alone t 0.34.
- **F6:** Within the burst cases the stretch effect is the weak and skewed part: t 1.07 over 5 days and t 1.79 over 10 days (t 2.13 without DOGE, Spearman 0.13 with p 0.04), and the top stretch tercile's +8.6 % mean sits on a median of -0.4 %; clipping returns removes the 5-day slope (t 0.09) but leaves the 10-day slope at t 1.53.
- **F7:** The pattern is not stable by year: the burst stretch slope over 5 days was negative in 2016 (t -2.52, 10 cases) and 2019 (t -3.88, 22 cases), and positive but under t 1.3 in 2020 and 2021.

## Ideas
- `127-03.c1_stretched-quiet-rise-continues` (from F4, F5, F3): In a rising market, the further a coin's close stands above its 20-day mean, measured in its usual 20-day one-day moves, the larger its rise over the next 10 days, and the lighter its last 5 days' volume against the 30 days before them, the larger that rise.
- `127-03.c2_stretched-burst-rise-continues` (from F1, F2, F6): In a rising market, after a 5-day spell traded on heavier volume than the prior 30-day average, the further the close stands above its 20-day mean, measured in its 20-day swing, the larger the rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

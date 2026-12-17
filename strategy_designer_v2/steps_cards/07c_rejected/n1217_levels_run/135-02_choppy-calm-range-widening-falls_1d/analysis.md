---
line: 7.c no effect
backtest: 135-02_choppy-calm-range-widening-falls_1d
idea tested: 135-02_choppy-calm-range-widening-falls
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6221 USD
---
## Findings
- **F1:** In the explore half, within choppy calm, cases with the widening signal on fell about as much as cases with it off. Signal-on cases had a 10-day excess of -1.95 % (t -1.10, 45 cases on 37 days). Signal-off cases had -2.51 % (t -0.96, 44 cases on 29 days). All choppy-calm grid bars together had -2.2 % (t -1.29, 89 cases on 59 days). So the small fall belongs to the regime, not to the widening.
- **F2:** Larger widening does not bring larger falls.
- **F3:** On all windows, step 5 found the opposite of the idea.
- **F4:** The fall in the explore half after signal-on cases comes from LTC. LTC gave -4.96 % (t -2.92, 22 cases). Without LTC, signal-on cases gave +0.93 % (t 0.35, 23 cases) and signal-off cases -3.2 % (t -1.03, 32 cases).
- **F5:** The result is not stable across windows. Window w1 gave -4.7 % (t -3.60, 7 cases) and w18 -8.6 % (t -1.54, 9 cases). Windows w11 (+7.5 %, 4 cases), w13 (+1.6 %) and w14 (+4.3 %) went the other way.
- **F6:** At 20 days, choppy calm falls whatever the widening, so a longer horizon does not rescue the idea.
- **F7:** At 5 days the correlation leans slightly the idea's way but carries no usable move. It is -0.061 on average, with 80 % of offsets negative, yet signal-on cases gave -0.24 % (t -0.19, 87 cases).
- **F8:** Splitting the widened cases does not separate them, so neither refinement is worth testing.
- **F9:** Outside choppy calm, the widest-range third rose over the next 10 days in choppy agitated (+16.8 %, 9 cases) and falling agitated (+6.4 %, 10 cases). In rising agitated the low-widening third gave +7.1 % (t 1.68, 24 cases). These regimes are outside the brief's regime and are thin.

## Ideas
- No ideas: The theme's effect is not in the data. In choppy calm, widening ranges are followed by no fall beyond what the regime already shows, at 5, 10 or 20 days (F1, F6, F7). The effect is not graded (F2), it reverses on the full data (F3), and the explore-half fall comes from one coin and two windows (F4, F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.c no effect
backtest: 133-06.b1_underrun-bounce-wider-market_1d
idea tested: 133-06.b1_underrun-bounce-wider-market
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4174 USD
---
## Findings
- **F1:** The tested idea is not in the data at its own horizon or any other. On the 2-bar grid, the one-day gap under the group has a Spearman correlation of -0.021 with the drift-adjusted return (t -1.36, 4,330 cases). The top-z decile earns +0.66 % (t 0.86) and the bottom-z decile +0.55 % (t 1.06), so there is no gradient. At 5 and 10 days the correlations are +0.012 and -0.026 (t 0.50 and -0.72). Step 5 agrees: unusual move +0.08 % per case, t 0.55, strength 0.011, while one trade costs 0.34 %.
- **F2:** Laggards and leaders behave alike. Over the next day, the forecast-weighted drift-adjusted return is +0.29 % (t 1.23, 4,017 cases) on the lag side and +0.64 % (t 1.53, 3,277 cases) on the lead side. Over 2 days it is +0.43 % (t 1.16) and +0.28 % (t 0.38). The size of the gap barely ranks the move (Spearman of |z| with the return: 0.030 lag side, 0.005 lead side).
- **F3:** The bounce shows only when the whole group fell on the day. For a coin more than one standard deviation under the group (z < -1) with both its own and the group's day down, the next day returns +1.24 % above drift (t 2.02, 217 cases) and +0.44 % above the group (t 1.56). The same gap on a day the group rose gives -0.47 % (t -1.07, 330 cases) when the coin fell and -0.09 % (t -0.21, 286 cases) when it rose.
- **F4:** On rising days, the leader keeps outrunning the group. For a coin more than one standard deviation above the group (z > 1) with both its own and the group's day up, the next day returns +1.07 % above the group (t 2.54, 435 cases) and +0.83 % above its own drift (t 1.55). Leaders on a falling group day lag the group next day by -0.86 % (t -1.91, 159 cases).
- **F5:** The lag effect also splits by regime and year, but the evidence is weaker.

## Ideas
- `133-06.b1.c1_down-day-laggard-next-day-bounce` (from F3, F1, F2): A coin whose one-day return drops further below the average one-day return of the other coins in its market rises over the next day, only on days when the other coins' average one-day return is itself negative, and the larger that one-day drop under the group, the larger the rise.
- `133-06.b1.c2_up-day-leader-carries-on` (from F4, F2): A coin whose one-day return rises further above the average one-day return of the other coins on a day when that average is itself positive keeps rising over the next day, and the larger its lead over the group, the larger the rise.
- `133-06.b1.c3_choppy-agitated-laggard-bounce` (from F5, F1): In a choppy, agitated market, a coin whose one-day return drops further below the average one-day return of the other coins in its market rises over the next 2 days, and the larger that one-day drop under the group, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

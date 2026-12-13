---
line: 7.c no effect
backtest: 096-02.c2.g2_calm-uptrend-wide-day-decline_1d
idea tested: 096-02.c2.g2_calm-uptrend-wide-day-decline
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4381 USD
---
## Findings
- **F1:** In rising calm markets, wider days are followed by relatively higher prices, not lower ones. On the non-overlapping grid, the widest third of days gives the short side an excess of -0.36 % at 1 day (t -1.36, n 401), -1.40 % at 3 days (t -1.65, n 130), -1.94 % at 5 days (t -1.31, n 78) and -13.0 % at 15 days (t -1.44, n 22). The narrowest third sits near 0 at every horizon (+0.15 %, +0.51 %, +0.03 %, -0.68 %).
- **F2:** The brief's exact situation is a down day closing in the lowest third of its range in rising calm, counted as non-overlapping events. There, the wider the day, the more the coin rises against its drift afterwards. The slope of the short-side excess on width is negative at every horizon: t -2.91 at 1 day (242 events), -2.47 at 2 days, -1.64 at 3 days, -1.97 at 5 days, -0.72 at 10 days and -2.15 at 15 days (55 events). This is the rebound the brief names as its own falsification.
- **F3:** Among those low-closing down days in rising calm, the widest third earns the short side -1.40 % the next day (t -3.19, 81 events). The deepest-falling third earns it -1.00 % at 1 day (t -2.25), -2.33 % at 3 days (t -2.04), -2.24 % at 5 days and -4.96 % at 10 days. A staircase of further declines does not appear.
- **F4:** Rising agitated markets show the same rebound after wider low-closing down days, and more strongly. The slope t is -2.96 at 2 days, -2.33 at 5 days and -3.90 at 15 days (84 events). The calm-versus-agitated contrast the brief requires is absent.
- **F5:** The rebound after wide low-closing down days in rising calm is concentrated after a weaker prior 20-day run. In the lower half of the prior run, the slope t is -3.00 at 1 day, -2.90 at 2 days, -3.00 at 3 days and -3.59 at 5 days; in the upper half it is about 0 (t -1.26, -0.96, -0.01, +0.01).
- **F6:** Shorting in rising calm fights the coins' drift. The short side's total move is negative at almost every horizon and width tercile, for example -5.25 % at 15 days for narrow days and -17.6 % for wide ones. Step 5's measured total move is -2.30 % per case against a 0.29 % trade cost, and the book's Sharpe is -1.98.
- **F7:** The only positive short-side pocket is the shallowest-falling third of low-closing down days in rising calm. It earns +1.76 % at 3 days (t 2.09, 59 events) and +3.07 % at 5 days (t 2.77, 45 events), but -0.46 % at 15 days and about 0 at 1 day. This is a narrow, non-shock day, not the theme's situation, and is one positive among many horizons and cuts tested.

## Ideas
- No ideas: The theme's effect is not in the data. In rising calm markets, wider low-closing down days are followed by a rebound that grows with the width (F2, F3), the same holds in rising agitated markets (F4), and the short side loses to the drift (F6), so nothing on the theme supports a short position.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

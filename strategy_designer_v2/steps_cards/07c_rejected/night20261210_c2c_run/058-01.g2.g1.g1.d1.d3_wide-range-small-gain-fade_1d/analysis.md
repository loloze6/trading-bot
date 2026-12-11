---
line: 7.c no effect
backtest: 058-01.g2.g1.g1.d1.d3_wide-range-small-gain-fade_1d
idea tested: 058-01.g2.g1.g1.d1.d3_wide-range-small-gain-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4037 USD
---
## Findings
- **F1:** In falling agitated bars the coin rose more than its usual drift at every horizon, against the short side: the excess over the coin's all-window mean was +0.55 % over the next day (t 2.42, 333 non-overlapping cases), +1.10 % over 2 days (t 2.36, 165), +1.38 % over 3 days (t 2.32, 110) and +2.42 % over 5 days (t 2.05, 67).
- **F2:** After a rise, the theme's situation, the coin also went on rising rather than giving the rise back. After a positive 3-day return the excess was +0.65 % over the next day (t 2.23, 195 cases) and +1.85 % over 3 days (t 2.53, 64). After a positive 5-day return in its middle tercile of size against the 30-day swing, it was +1.28 % over the next day (t 2.14 with same-day cases summed, 68) and +3.61 % over 3 days (t 2.02, 27).
- **F3:** A larger rise did not lead to a larger give-back. The correlation between the rise's size against the swing and the excess that followed was +0.05 next day and -0.01 over 3 days (192 up days). The top tercile of 5-day rises was followed by +0.08 % next day (t 0.16) and +0.51 % over 3 days (t 0.34), not by a fall.
- **F4:** The only cases on the short side were the smallest up days, and they reversed within days:
- **F5:** Even that small next-day dip on small up days was not stable. By year it was +3.29 % in 2018 (8 cases), -0.20 % in 2019, +0.70 % in 2020 and -0.86 % in 2021. By coin it was -1.36 % on ATOM (7 cases) and +0.07 % to +0.23 % on BTC, XMR and ZEC.
- **F6:** The tested first-up-day fade had no measurable effect and was smaller than one trade's cost:

## Ideas
- No ideas: In falling agitated markets, rises of 1 to 5 days were followed by further gains above the coin's usual drift (F1, F2). The give-back did not grow with the rise's size (F3). The only short-side dips were small, short-lived and changed sign across years and coins (F4, F5). So the brief's effect, a short-side give-back after rises, is not in the data. The brief itself counts further rises as evidence that its theory is wrong.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

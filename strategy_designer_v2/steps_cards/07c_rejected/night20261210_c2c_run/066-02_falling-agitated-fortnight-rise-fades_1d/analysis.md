---
line: 7.c no effect
backtest: 066-02_falling-agitated-fortnight-rise-fades_1d
idea tested: 066-02_falling-agitated-fortnight-rise-fades
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3768 USD
---
## Findings
- **F1:** In falling agitated markets the 14-day rise was followed by more rise, not by a fall. Across all 313 regime bars (overlapping), the drift-adjusted next 5 days were +5.1 % (t 4.9, 50 bars) for rises of 0.5 to 1 swing, +4.5 % (t 2.4, 22 bars) for 1 to 1.5 swings and +4.6 % (t 3.4, 53 bars) above 1.5 swings. On the 0-offset grid, the 39 rise cases averaged +2.2 %.
- **F2:** The grading the idea needs is absent or points the other way. The 5-day slope on the size of the rise was +0.009 (t +0.40, 39 cases) at grid offset 0 and +0.045 (t +2.04, 33 cases) at offset 2. The largest-rise quintile was followed by +2.3 % (t 0.8) over 5 days, against +6.4 % (t 4.2) for the next quintile.
- **F3:** The step-5 test read the same thing at the plan's horizon. The slope t was -0.13 over 240 cases and the mean drift-adjusted 5-bar return was +0.42 %. The unusual move in the short direction was -1.24 % (t -1.43) per case, while one trade cost 0.31 %.
- **F4:** What the market did instead was rise almost everywhere in this regime, from any recent move. 60.7 % of the drift-adjusted 5-day returns were positive, and every coin's mean was positive: BTC +2.0 % (t 2.9, 141 bars), XMR +5.1 % (t 4.8), ZEC +2.8 % (t 2.3), ATOM +3.5 % (t 2.3).
- **F5:** The upward bias also held in every year. All-case 5-day means were +7.6 % in 2018, +1.3 % in 2019, +5.1 % in 2020 and +2.1 % in 2021.
- **F6:** The only graded reversal in this regime is on the fall side, which is a long bet. The slope of the 5-day return on the 14-day move was -0.143 (t -2.62, 24 cases) for falls, and the deepest-fall quintile was followed by +7.3 % over 5 days (t 2.7) and +15.3 % over 10 days (t 4.2).
- **F7:** No horizon, rise size, recent one-day move or coin gave a short edge. The smallest rises (0 to 0.5 swing) were the weakest bin, but they were flat rather than falling: -0.08 % over 5 days (t -0.06) and -0.8 % over 10 days (t -0.48). Every one-day-move bin and every rise-from-14-day-low bin had a positive mean at 3, 5 and 10 days.

## Ideas
- No ideas: The theme's effect is not in the data for short positions in falling agitated markets. Swing-scaled two-week rises there were followed by further drift-adjusted rises, with no grading toward a fall at any horizon, coin or year (F1, F2, F4, F5, F7). The only reversal found is the rebound after falls, which is a long bet outside this research's side (F6).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

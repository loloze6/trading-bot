---
line: 7.c no effect
backtest: 096-02.c2.g3_calm-uptrend-swing-expansion-decline_1d
idea tested: 096-02.c2.g3_calm-uptrend-swing-expansion-decline
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4035 USD
---
## Findings
- **F1:** The tested swing-expansion ratio predicts nothing at any horizon in rising calm bars. Its pooled slope t on the non-overlapping grid is +0.41 at 1 day (1041 cases), +1.09 at 3 days (337), +0.73 at 5 (198), +0.18 at 10 (97), +0.25 at 15 (58) and -0.07 at 20 (46). Every t is under 2, and all but the last point toward higher, not lower, returns.
- **F2:** Over the plan's 15 days, the two highest quintiles of the ratio ended +6.85 % and +6.34 % above the coin's normal drift, against +1.95 % for the lowest quintile. The largest expansions came before more rise, not less.
- **F3:** Short-only, the idea runs against a rising coin. Its cases carry a drift of -2.73 % per 15 days in the short's direction, its unusual move is -1.41 % with t -0.80 (138 days), and the book's Sharpe was -1.24, with -32 bps a day on days in a position.
- **F4:** The brief's own situation was a down day that closes below its open, scored by its range against the coin's 60-day mean range and by how near its low it closes. In rising calm markets it was followed by a rebound, not a decline. The excess was +1.46 % over 3 days (t 3.33, 313 cell events) and +2.41 % over 5 days (t 2.83, 215), against +0.59 % (t 0.76) for all rising-calm grid bars over 5 days.
- **F5:** The rebound does not shrink as the shock grows. The slope of the excess return on the shock score is positive at 3, 5 and 15 days (t +1.74, +1.07, +1.93). Over 15 days the score's terciles go -5.5 %, +4.0 %, +9.5 %, and the down-move z-score version shows +1.45 % over 3 days (t 3.30).
- **F6:** The same shocks in rising agitated markets rebound just as much: +1.94 % over 3 days (t 3.46, 429) and +3.09 % over 5 days (t 3.88, 295). This is the opposite of the brief's claim that only calm uptrends carry the forced-selling staircase.
- **F7:** No part of the data shows a clear decline after the shocks. The only negative pockets are tiny: in the top half of the score over 15 days, ADA has 2 cases and BCH 1, and the year 2021 has 13 cases at -7.5 %. Against them, ETH has 14 cases at +17.9 % and 2017 has 5 cases at +68 %, so no coin, year or horizon supports a short.

## Ideas
- No ideas: In rising calm markets the brief's shock days and swing expansions are followed by a rebound that grows with the shock (F4, F5), and the same holds in agitated uptrends (F6). Nothing in the data supports a short on this theme (F1, F2, F7), so the theme's effect is not in the data for the short side this research is limited to.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

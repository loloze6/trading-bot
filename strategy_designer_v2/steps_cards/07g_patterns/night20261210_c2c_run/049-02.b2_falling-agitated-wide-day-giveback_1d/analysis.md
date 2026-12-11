---
line: 7.g patterns
backtest: 049-02.b2_falling-agitated-wide-day-giveback_1d
idea tested: 049-02.b2_falling-agitated-wide-day-giveback
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2437 USD
---
## Findings
- **F1:** Inside falling agitated in the explore half (364 coin-days: BTC 169, XMR 80, ZEC 63, ATOM 52), the next-day return beat the coin's all-window mean by +0.426 % a day (t 1.96), so the regime's own drift ran against a short.
- **F2:** The close's place in the day's range gave no next-day lean: its quintiles ran +0.51 %, +0.92 %, -0.10 %, +0.30 % and +0.50 % from the low close to the high close (Spearman -0.037, t -0.70, 364 cases).
- **F3:** The width against the past 30 days added no gradient either (Spearman -0.014, t -0.25). In the widest tercile, a close near the high was followed by +0.23 % and a close near the low by +0.99 %. That leans the way the brief says, but both are rises, so the short loses either way (cells of 27 to 44 cases).
- **F4:** The one stand-out cell is long-side: a day whose close sat far below its open within the range (bottom body quintile) was followed by +1.61 % (t 3.21, 73 cases). Among about 100 cells read, on the long side and off this research's short-only box, it does not count as a finding to act on.
- **F5:** No short-side pattern stood out. I read 12 measures against the next day and 6 against the next 5 days on a 5-day grid, plus weekday, year and the width-by-close cross. No cell with a mean below 0 reached |t| above 1.2: the lowest were the 20-day distance from high quintile 2 at -0.59 % (t -1.18) and Wednesday at -0.49 % (t -0.75). 2019 was the only year with a negative mean (-0.22 %, 93 days).

## Ideas
- No ideas: In the falling agitated explore days the next-day and five-day moves lean up, not down (+0.43 % a day, t 1.96). Across 18 measures, the weekday, the year and the width-by-close cross, no short-side grouping separated from chance (none reached |t| 1.2), so there is no short pattern to propose in this box.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 103-02.g1.d1.b1.g1_calm-chop-wide-day-five-days_1d
idea tested: 103-02.g1.d1.b1.g1_calm-chop-wide-day-five-days
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3943 USD
---
## Findings
- **F1:** The day's width against its 20-day mean range only predicts the next 5 days on one grid alignment. On the plan's grid (offset 0) the slope t is 2.14 over 88 cases, with the lowest quarter at -4.4 % excess and the highest at +2.1 %. Shifting the 5-day grid by 1, 2, 3 and 4 days gives slope t of 1.05, 0.35, 0.32 and -0.19. So the 5-day effect is not robust.
- **F2:** The width effect is clearest over the next 1 to 2 days and fades after that. The width slope t is 2.21 at 1 day (553 cases) and 2.55 at 2 days (278 cases), then 1.16 at 3 days (183), 2.14 at 5 days (108) and 0.82 at 10 days (55).
- **F3:** Narrow days (width below the 20-day mean) do come before weaker days than wide ones, mostly over 2 days. Over 2 days narrow days average -1.32 % excess against +1.05 % for wide days (115 narrow cases). Over 1 day it is -0.54 % against +0.19 %. This is the brief's 2-day effect, which the regime map already holds in choppy calm long (103-02.g1.d1.b1, wide day lift more coins).
- **F4:** Where the day closed in its range (close location) does not give a stable signal. Its 5-day slope t is +2.04 on grid offset 0 but -2.33 on offset 1, and over 1, 2, 3 and 10 days it is 0.65, -1.31, 0.47 and 0.07.
- **F5:** No other angle stood out against the 5-day excess return on the 108 choppy-calm grid cases:
- **F6:** At 5 days the book cannot pay its costs. The idea's total move per case is +0.26 % against a trade cost of 0.35 % (0.7 times the cost), and its unusual move is -0.28 % (t -0.48, 335 days). The book's Calmar is 0.036 for a +2.4 % yearly return.

## Ideas
- No ideas: The only effect that stands out after looking at many angles is the width effect over 1 to 2 days (F2, F3), which is the brief's own idea and is already held in choppy calm long (103-02.g1.d1.b1). Its 5-day version depends on the grid's alignment (F1), and the other angles show only noise (F4, F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

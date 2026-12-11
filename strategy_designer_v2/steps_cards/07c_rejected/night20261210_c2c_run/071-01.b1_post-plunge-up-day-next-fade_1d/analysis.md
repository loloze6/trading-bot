---
line: 7.c no effect
backtest: 071-01.b1_post-plunge-up-day-next-fade_1d
idea tested: 071-01.b1_post-plunge-up-day-next-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4351 USD
---
## Findings
- **F1:** The test measured what it meant to measure, and in this half it shows no grading: the forecast follows the prior 5-day return closely (Spearman 0.90 with the swing-scaled 5-day return). Next-day excess is -0.78 % (t -0.82, n 23) in the strongest forecast third, +0.16 % (t 0.29) in the middle third and -1.05 % (t -1.37) in the weakest. So the short has no next-day edge, matching step 5's -0.09 % (t -0.27, 298 days).
- **F2:** What the market did instead was keep rising. Up days in falling agitated markets have a next-day excess over the coin's mean of +0.003 % (t 0.01, n 154), with 57 % of next days up. Up days after a rising 5-day stretch continue (top quartile: +0.75 % next day, t 1.27; +1.97 % over 2 days, t 2.30). Down days in this regime rebound (+0.93 %, t 2.33, n 112), most after the largest falls (+1.77 %, t 2.64).
- **F3:** The tested gradient does appear among up days after the steepest prior 5-day drop, at a longer horizon than the plan's. Next-day excess is -0.82 % (t -1.30, n 38) and 2-day excess is -1.43 % (t -1.61), against +1.97 % in the rising quartile. Among up days after a 5-day drop (n 68), the Spearman correlation between the steepness of the drop and the later return is 0.25 over 2 days (p 0.04) and 0.28 over 3 days (p 0.02), but -0.02 over 1 day (p 0.88).
- **F4:** Measured on the prior 10-day return, the giveback is clearest over 2 days. The steepest tercile of up days has a 2-day excess of -1.62 % (t -2.48, n 50; next day -0.83 %, t -1.64). The middle tercile has +1.85 % (t 2.30) and the rising tercile +2.02 % (t 3.02). These are single-coin cases with overlapping 2-day spans.
- **F5:** The same direction shows more weakly in falling calm markets. Up days in the steepest 5-day quartile there have a next-day excess of -0.59 % (t -1.08, n 72) and a 2-day excess of -0.77 % (t -1.05), against -1.43 % over 2 days in the agitated regime. The theory's agitated-only claim is therefore only partly supported.
- **F6:** The evidence is thin and uneven. On a non-overlapping 2-day grid, the steep third of up days after a 5-day drop gives -3.29 % (t -1.47) on only 9 cases. By year, the steep half is negative in 2019 (-0.89 %, t -2.40, n 9), 2020 (-1.60 %, n 3) and 2021 (-0.59 %, n 20). By coin it is negative on BTC (-0.89 %, n 23) and ZEC (-0.92 %, n 7), all on small counts.
- **F7:** Against the 0.31 % cost of a trade, the 2-day giveback after the steepest prior drops is large enough to pay: about 1.4 % to 1.6 % of excess (F3, F4), roughly 5 times the cost. The tested next-day measure came to -0.09 % per case (-0.3 times the cost).

## Ideas
- `071-01.b1.c1_post-slide-rebound-two-day-fade` (from F4, F3, F7): In a falling, agitated market, an up day is partly given back over the next two days, and the steeper the coin's 10-day return before that up day, the larger the fall over those two days.
- `071-01.b1.c2_post-plunge-up-day-two-day-fade` (from F3, F1, F7): In a falling, agitated market, an up day is partly given back over the next two days, and the steeper the coin's 5-day return was before that up day, the larger the fall over those two days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

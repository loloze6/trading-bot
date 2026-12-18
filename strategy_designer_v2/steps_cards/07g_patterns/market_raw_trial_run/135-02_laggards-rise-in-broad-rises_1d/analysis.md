---
line: 7.g patterns
backtest: 135-02_laggards-rise-in-broad-rises_1d
idea tested: 135-02_laggards-rise-in-broad-rises
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6241 USD
---
## Findings
- **F1:** The tested laggard effect does not appear when breadth and gap are crossed. In the top breadth quintile (net breadth 0.2 to 0.65), coins in the largest-gap tercile ran +4.43 % above drift over 5 days, but with t 1.11 over 43 days. The smallest-gap tercile ran +0.57 % (t 0.34). The lowest breadth quintile gave a similar pattern of +2.42 % and +2.16 % with t under 1. So the gap's grading is no larger in broad rises than in broad falls.
- **F2:** Across breadth quintiles the 5-day excess return does not rise with breadth. The five quintiles gave +1.37 %, -2.20 %, -1.54 %, +0.45 % and +2.06 %, every t between -1.02 and 0.96. Behind/ahead of the market mean (rel_to_mkt quintiles) gave no ordered effect either: +1.59 %, -1.30 %, +1.05 %, -1.07 %, -0.29 %, |t| at most 1.55.
- **F3:** Laggards do not beat leaders; if anything the leaders do slightly better. The coin's own 10-day move was graded slightly the other way: the top own-move quintile gained +2.62 % over 5 days (t 1.47, 148 days) and the second-lowest lost -2.34 % (t -1.39). In rising trend the same split was +3.98 % (t 1.16) against -2.87 % (t -1.94). This is weak momentum, not catch-up.
- **F4:** After a day on which the run's other coins fell together sharply, the coin rose more than usual the next day. Days with the other coins' mean return at or below -2 of its usual daily size were followed by +3.89 % above drift (t 2.22, 249 cases on 52 days). Days between -2 and -1 were followed by +0.75 % (t 1.02). Ordinary days were followed by -0.25 % (t -1.57). This is graded with the size of the fall.
- **F5:** A sharp one-day fall of the coin itself was also followed by a next-day rise, of the same sign in every agitation state and in both halves of the windows. Falls of at least 2 of its own 20-day daily swing gave +2.07 % (t 1.76) when agitated, +0.67 % (t 0.75) when calm and +1.85 % (t 1.84) when the regime was unknown. They gave +1.16 % (t 1.31) in w1-12 and +1.86 % (t 1.38) in w13-18. Falls between -2 and -1 gave +0.03 % to +1.45 %. Over 2 days in a rising trend the same falls gave +3.56 % (t 2.51, 32 days).
- **F6:** The size of F4's move clears the cost of a trade. The next-day excess of +3.89 % is about 12 times the 0.33 % cost, while the tested idea's unusual move of +0.20 % is 0.6 times it. Even so, F4's t of 2.22 is only marginal given the roughly 15 angles I looked at.
- **F7:** The book's gain comes mostly from the market's own rise, not from the laggard signal. Its per-coin-day gain in a position was 37.2 bp with t 3.28 in a rising trend, against 14.4 bp (t 1.36) when falling and 26.7 bp (t 1.61) when choppy. Its best and worst deciles sit at the same average 10-day market moves (0.195 and 0.201) and allocations (0.75 and 0.78). The book is a levered long on broad rises, which is why it trails holding (Sharpe minus holding's: -0.46).

## Ideas
- `135-02.g1_market-wide-sharp-fall-rebound` (from F4, F5, F6): After a day on which the run's coins fell together sharply, against the size of their usual daily move, a coin rises over the next day. The sharper and broader that day's common fall, the larger the coin's rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.c no effect
backtest: 123-03_lower-highs-delayed-fall_1d
idea tested: 123-03_lower-highs-delayed-fall
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3863 USD
---
## Findings
- **F1:** In the falling, agitated regime the coins rose rather than fell. 63.1 % of the 342 overlapping 7-day returns were above 0. On the non-overlapping 7-day grid, days with no lower-high run rose +6.77 % (t 2.88, 32 cases), and every coin's mean 7-day return was positive: ATOM +12.5 %, BTC +3.6 %, XMR +5.1 %, ZEC +5.2 %, with t from 1.26 to 1.96. The short side of this theme fought a rebounding market, so the book's total move per case was -1.25 % against a 0.31 % cost.
- **F2:** Longer runs of lower highs did not bring a fall. They only rose a little less. The mean overlapping 7-day return by run length was +5.67 % (run 0, n 191), +4.19 % (1, n 93), +4.30 % (2, n 48), +1.49 % (3-4, n 26) and +3.73 % (5+, n 6). The Spearman correlation of run length with the 7-day return was -0.18 (p 0.19) on the non-overlapping grid and -0.05 (p 0.61) with the 3-day return. No run bucket had a significantly negative forward return.
- **F3:** The delayed window the idea named (close one day after the signal to close seven days after) also showed no decline. On the 7-day grid it was +1.94 % after runs of 2 or more (t 0.79, 12 cases) and +4.65 % after shorter runs (t 2.41, 41 cases). The verdict's graded slope t was +0.32 over 234 cases.
- **F4:** Runs of lower highs that also made lower lows were followed by rises, not falls. Their 7-grid 7-day mean was +6.60 % (t 2.43, 7 cases) for length 1 and +0.10 % (t 0.02, 3 cases) for length 3 or more. Grading the run by how deep its highs dropped gave no ordering: the deep, middle and shallow terciles rose +4.55 %, +3.17 % and +4.60 % over 7 days.
- **F5:** What the market did instead in this regime was continue upward after rising highs. The overlapping 14-day return grew with the run of higher-or-equal highs: +8.01 % (run 0, n 174), +9.25 % (1), +10.70 % (2), +11.60 % (3) and +16.65 % (4+, n 24). This is a long-side effect, outside this research's short-only box.
- **F6:** Where a short-leaning pocket appeared, it was too small to act on. Runs of 3-4 lower highs had a 3-day grid mean of -1.82 % (t -0.63, 6 cases). Runs of 2 or more on ZEC averaged -0.86 % over 7 days (overlapping, n 10).

## Ideas
- No ideas: In falling, agitated markets, runs of lower highs were followed by rises (7-day means of +1.5 % to +5.7 % whatever the run's length, with no graded or delayed decline and no part of the data with a reliable fall, F1-F4, F6), so the theme's short effect is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

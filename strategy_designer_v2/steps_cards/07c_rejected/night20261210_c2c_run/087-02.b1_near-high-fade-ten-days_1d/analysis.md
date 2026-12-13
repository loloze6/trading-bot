---
line: 7.c no effect
backtest: 087-02.b1_near-high-fade-ten-days_1d
idea tested: 087-02.b1_near-high-fade-ten-days
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3987 USD
---
## Findings
- **F1:** In the falling agitated regime the short side loses at every horizon. On every non-overlapping case, the short-side unusual move is -1.63 % over 3 days (t -2.63, 104 cases), -2.79 % over 5 days (t -2.24, 63), -6.10 % over 10 days (t -1.98, 32) and -11.6 % over 20 days (t -1.33, 13). The coins rose more than their normal drift, whatever the gap to the month's high.
- **F2:** The rebound is largest far below the 30-day closing high, not near it. Over 10 days, the farthest gap quintile (mean gap -5.2 swings) had a short-side unusual move of -16.3 % (t -4.19, 7 cases). The nearest quintile (mean gap -0.09) had +3.6 % (t 0.56, 7 cases). The Spearman correlation of gap with the short-side move was +0.24 (p 0.19) over 10 days and +0.04 (p 0.77) over 5 days, so there is no reliable grading in the idea's direction.
- **F3:** Closes at or within one swing of the high give no fall the short can use at any horizon. Within one swing below the high, the short-side unusual move was -0.79 % over 1 day (t -1.19, 49 cases), +1.47 % over 3 days (t 1.40, 13 cases), -4.55 % over 5 days (t -1.42, 8 cases) and -8.16 % over 10 days (t -1.17, 5 cases). At the high itself it was -0.33 % over 1 day (t -0.58, 38 cases), -1.93 % over 3 days (t -1.39, 13 cases), -0.31 % over 5 days (t -0.08, 9 cases) and +4.83 % over 10 days (t 0.54, 5 cases). This matches step 5's -1.67 % per case (t -0.86, 97 cases, 70 days), where the nearer half did worse than the farther half by -0.48 %.
- **F4:** Near-high closes after an up day went on rising against the short. Over 5 days the short-side move was -3.51 % (t -1.14, 14 cases), and over 10 days -3.24 % (t -0.45, 8 cases). The brief's own falsifier, a fade only after up days, does not even show.
- **F5:** The short side's loss is spread across the data, not caused by one part of it. Over 3 days every coin with cases was negative: BTC -1.30 % (t -1.43, 47), XMR -2.66 % (t -1.96, 19), ZEC -1.50 % (t -1.08, 21) and ATOM -1.56 % (t -0.87, 17). Every window with cases was negative too: w7 -3.35 %, w10 -0.53 %, w13 -4.45 % (t -2.87) and w17 -0.94 %. By 30-day return, every tercile was negative over 3 days, the lowest at -2.79 % (t -2.28).
- **F6:** The idea is a small fraction of the cost of trading it. Step 5 measured the near-high short case at -0.121 of a usual 10-day move (16.18 %), with a total move of -2.75 %, which is -8.9 times the 0.31 % cost of a trade. The book's Sharpe was -0.85 and its Calmar -0.41.

## Ideas
- No ideas: In falling agitated markets, closes near the 30-day closing high are followed by no graded fall at any horizon from 1 to 20 days (F2, F3, F4). The only effect present is a broad rebound that hurts every short in the regime, largest far below the month's high (F1, F2, F5), and acting on it would mean a long position, outside this research's short-only side, so the theme's effect is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

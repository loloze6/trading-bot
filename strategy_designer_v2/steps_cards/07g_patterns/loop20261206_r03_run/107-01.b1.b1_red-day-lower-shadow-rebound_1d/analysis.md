---
line: 7.g patterns
backtest: 107-01.b1.b1_red-day-lower-shadow-rebound_1d
idea tested: 107-01.b1.b1_red-day-lower-shadow-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3603 USD
---
## Findings
- **F1:** The tested idea does not hold on red days in rising agitated markets: across quintiles of lower shadow against the 20-day mean range, the 3-day excess returns are -1.58 %, +0.09 %, +1.77 %, -0.19 % and +0.48 % (45 grid cases each), with no rise from short to long shadows. This matches step 5's unusual move of +0.08 % (t 0.18, 631 days).
- **F2:** On all rising agitated days of the 3-day grid (497 with a shadow value), a longer lower shadow points the wrong way. Excess returns fall from +1.76 % in the shortest-shadow quintile to -0.50 % in the longest (Spearman rho -0.087, p 0.053). This is the brief's own "longer shadows bring no larger rise" failure, but it is not reliable either way.
- **F3:** The strongest pattern among the 14 bar measures is a large green body against the 20-day mean range. Its top quintile shows +2.81 % 3-day excess return (t 2.28, cases of one day summed, about 100 cases), but the grading across all quintiles is flat (rho 0.046, p 0.31; quintiles +0.35 %, -0.10 %, +0.64 %, -0.78 %, +2.81 %). With 28 quintile tails read, a t of 2.28 does not stand out from chance.
- **F4:** Closeness to the 20-day high gives +2.32 % in its top quintile (t 1.99, rho 0.073, p 0.11). The 10-day return gives +2.54 % (t 1.80, rho 0.067, p 0.12). Both are below what many angles require, and they overlap the rising-market high-nearness and continuation strategies the regime map already holds (034-01, 034-02, 103-02.d1.e2).
- **F5:** The regime's own 3-day excess return is +0.22 % over 603 grid cases, and it is not stable over time. 10 of the 15 windows with cases are negative (for example w7 -5.82 %, w17 -2.10 %, w18 -2.74 %). The gain comes mainly from w5 (+3.07 %, 80 cases) and w16 (+1.51 %, 160 cases).
- **F6:** Weekday means swing from -1.93 % (Sunday) to +3.42 % (Tuesday) on about 85 cases each, which is noise for a 3-day return with an 8.8 % usual move. The book's coins also split by sign: ETH +0.24 % and BCH +0.40 % a day in a position, against ATOM -0.04 % and DOGE -0.14 %.

## Ideas
- No ideas: In rising agitated markets, no pattern among the 14 bar measures, the weekdays, the windows, the years or the coins stands out from chance once the number of angles is counted. The best candidates (a large green body, t 2.28; nearness to the 20-day high, t 1.99) are ungraded, below the bar for many tests, or already held on the regime map. The brief's lower-shadow effect is absent and, if anything, reversed (F1, F2).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

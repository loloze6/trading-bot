---
line: 7.g patterns
backtest: 133-01.c1.c1.g1.b1_broad-move-carries-more-coins_1d
idea tested: 133-01.c1.c1.g1.b1_broad-move-carries-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4175 USD
---
## Findings
- **F1:** The brief's laggard gap (the run's 3-day move minus the coin's own, scaled by the coin's usual 3-day move) does not predict the coin's unusual 3-day return, with a day-clustered t of -0.31 over 2,764 non-overlapping cases on 634 days, and -0.76 in rising markets (1,155 cases, 426 days).
- **F2:** After broad moves, where at least 60 % of the other coins moved the same way, the coin's unusual 3-day return in the market's direction shows no gradient across the laggard-gap quintiles: it runs from +0.82 % for the most behind to +0.59 % for the most ahead, with 365 to 366 cases per quintile and hit rates of 47 % to 53 %, so laggards do not catch up more.
- **F3:** The tested signal, the scaled 3-day market move times the unusual 3-day return, is strongest in rising markets (mean 0.0172, t 2.20, 1,155 cases on 426 days) but splits by agitation into rising agitated (t 1.32, 490 cases) and rising calm (t 0.06, 298 cases).
- **F4:** In rising markets the breadth of the move (the share of coins up minus down) gives a t of 2.41 (426 days), but this comes from windows w10–w18 alone (t 2.34, 210 days) against w1–w9 (t 0.66, 216 days), so it is not stable across the explore half.
- **F5:** In rising markets the coin's own largest scaled 3-day rises (top quintile, mean 2.24 usual moves) are followed by an unusual +3.34 % over 3 days against -0.34 % to +0.26 % in the other quintiles (231 cases each). The spread of those returns is wide (sd 22.5 %), and the clustered t of the graded own-move signal is only 1.62 (w1–w9 1.41, w10–w18 1.24). It also repeats the rising-continuation family the regime map already holds 27 times.
- **F6:** Of the 45 regime-box by signal tests, only choppy calm × laggard gap passed t 2 (t 2.50, 253 cases, 148 days), which is about what 45 tries give by chance. In the book, long bars earned +0.25 % against -0.15 % for short bars (2,498 and 1,970 bars), which mostly reflects the market's own rise.
- **F7:** The tested idea's total move per case, +0.13 %, is 0.4 times the 0.32 % cost of a trade. No pattern above (F3–F6) clears t 3 after this many angles, so none points to a move large enough to pay.

## Ideas
- No ideas: I looked at the laggard gap, market move, breadth, own 3- and 10-day moves, regime boxes, window halves, weekdays and the book's long/short and agitation splits. The theme's catch-up effect is absent (F1, F2), and nothing else stands out from chance after that many tests (F3–F6), so the theme's effect is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

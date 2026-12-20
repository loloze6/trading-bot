---
line: 7.b inconclusive
backtest: 134-01.g1.g1.g1.b1.b1.d2_slide-still-running-continues_1d
idea tested: 134-01.g1.g1.g1.b1.b1.d2_slide-still-running-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2358 USD
---
## Findings
- **F1:** In the explore half, the cases (forecast at -2 or below) fell 9.6 % more than the coin's normal 10-day drift (20 cases on 14 days, t 2.83), while the falling calm sharp falls that the forecast left flat showed no move (+0.2 %, 13 situations, t 0.09). The effect is on the side the idea predicts, and the test's own t was 2.73 over 59 days.
- **F2:** The test was inconclusive only because the grading check failed (Spearman |forecast| vs unusual move -0.10 over the whole record). In the explore half, the grading points the right way: Spearman of the forecast with the unusual move is -0.33 (a more negative forecast gives a larger fall). The strongest third of cases fell 14.9 % (t 3.09) against 6.3 % for the weakest third (t 2.24). So the failure comes from the check half, on only about 20 explore cases.
- **F3:** The slide two days after the fall carries the grading. Across all 37 falling calm sharp-fall situations, Spearman of the slide with the unusual move is -0.57. By quarter of slide, the unusual move is +11.8 % for the deepest (t 3.00), then +8.6 % (t 2.37), +1.3 % (t 0.87), and -1.3 % (t -0.53) when the coin had rebounded above the fall day's close.
- **F4:** The latest-day component adds little grading. Spearman of the latest day's return with the unusual move is -0.12 among cases and -0.29 across all situations. Cases whose latest day closed highest still fell 7.8 % (t 4.50), against 11.6 % (t 2.43) for the lowest third. Mixing this component into the forecast weakens the ranking the supporting check reads.
- **F5:** The effect is thin in place and time. The explore cases are on LTC (+10.9 %, t 2.48), XMR (+10.8 %, t 2.27) and XRP (+4.8 %, t 1.64) only, all in 2018 (+13.4 %, t 2.62) or 2019 (+5.0 %, t 1.75). Few coins were in falling calm with history, so more coins would add cases.
- **F6:** The size is large against cost. The unusual move is +5.09 % per case over 10 days (t 2.60, 50 days), 0.338 of a usual move, 16.5 times the 0.31 % cost of a trade. The problem is how sure the result is, not whether the book can pay.

## Ideas
- `134-01.g1.g1.g1.b1.b1.d2.b1_deeper-slide-falls-further` (from F1, F3, F4): In a falling calm market, after a one-day fall that is sharp against the coin's usual daily move, the further the coin's close two days later sits below the fall day's close (in usual daily moves), the larger its fall over the next ten days.
- `134-01.g1.g1.g1.b1.b1.d2.b2_slide-continues-more-coins` (from F1, F2, F5, F6): In a falling calm market, after a one-day fall that is sharp against the coin's usual daily move, the further the coin's close two days later sits below the fall day's close (in usual daily moves) and the lower its latest day closed, the larger its fall over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

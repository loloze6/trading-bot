---
line: 7.b inconclusive
backtest: 134-01.g1.g1.g1.b1.b1.d1.d1.d1_unrecovered-fall-short-three-days_1d
idea tested: 134-01.g1.g1.g1.b1.b1.d1.d1.d1_unrecovered-fall-short-three-days
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4072 USD
---
## Findings
- **F1:** In the explore half, falling calm falls of at least 2 usual daily moves that were unrecovered two days later were followed by an unusual short-side 3-day move of +6.4 % (t 2.87, 18 cases on 13 days), rising to +9.6 % over 5 days (t 3.61). Falls that recovered were followed by -0.9 % (t -0.91, 18 cases), so the unrecovered falls carry the effect.
- **F2:** The grading the test checked runs the wrong way. The deepest slide tercile (mean slide -1.55 usual moves) gave only +0.8 % over 3 days (t 0.25), while the mid tercile gave +9.9 % and the shallow one +8.6 %. The Spearman correlation between slide and the 3-day short move is +0.42 (n 18). This matches step 5's failed check (above-median minus below-median: -3.5 %), and it is why the result is inconclusive despite t 3.09.
- **F3:** The sharpness of the fall day itself grades the move in the predicted order:
- **F4:** The effect lives in falling calm. Unrecovered sharp falls in rising calm gave +1.1 % over 3 days (t 0.43, 6 cases) and in choppy calm -0.9 % (4 cases), against +6.4 % in falling calm. The falling calm effect points the same way on LTC (+8.9 %, t 3.95, 7 cases) and XMR (+5.2 %, 8 cases), and in both 2018 (+6.9 %) and 2019 (+5.8 %). The case counts are small (18 sharp unrecovered cases in the explore half).

## Ideas
- `134-01.g1.g1.g1.b1.b1.d1.d1.d1.b1_sharper-unrecovered-fall-slides-more` (from F1, F2, F3, F4): In a falling calm market, after a one-day fall that is sharp against the coin's usual daily move and that the coin has not recovered two days later, the sharper that fall day was (its return in usual daily moves), the larger the coin's fall over the next three days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

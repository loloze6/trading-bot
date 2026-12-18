---
line: 7.d confirmed, not profitable
backtest: 134-01.g1.g1.g1.b1.b1.d1.d1_unrecovered-fall-graded-by-slip_1d
idea tested: 134-01.g1.g1.g1.b1.b1.d1.d1_unrecovered-fall-graded-by-slip
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6452 USD
---
## Findings
- **F1:** The failed Calmar (0.17) comes from years outside the explore half. On the explore half the book's chained regime days (676 days, w1 to w18) end at 1.36, which is about +18 % a year by the per-year-in-regime rule, with a deepest fall of only 7.7 %. That is a Calmar near 2.3 there. All the explore-half gain was made in w8, w9 and w12, by LTC, XMR and XRP (sums 0.30, 0.32 and 0.06), so the deep fall behind 0.17 sits in the check half (2022 on), where step 5 found 69 cases on 36 days.
- **F2:** Most of each case's move comes in the first three days. Across the 15 signal cases on the explore grid (mean excess 10-day short return +11.6 %, t 3.7), the coin falls 8.1 % over the first 3 days after the signal bar. Over the following 10 days (day 3 to day 13) it falls only 3.2 %. The 10-bar hold therefore keeps the book exposed for 7 more days, which add little.
- **F3:** The excess 10-day fall is smaller when the coin had already slid hard over the three weeks before the fall day. Across all signal bars, by the coin's prior 20-day return:
- **F4:** The situation itself is confirmed as the theory states. Sharp falls in falling calm that had recovered above the fall day's close two days later earned +0.03 % excess over 10 days (n 19). All falling-calm grid bars without the signal earned +1.6 % (n 114). Unrecovered sharp falls earned +11.6 % (n 15).
- **F5:** Sizing by the slip does not rank the outcome.
- **F6:** A stop would hurt the book. 14 % of the position episodes went more than 3 % against the book at some point, and they still ended at +2.9 % on average (the others +5.3 %). The worst net trades were XMR's -12.6 %, -8.3 % and -6.1 % pieces in w9, w12 and w8. These are fragments of episodes that were positive in total: the worst episode was -2.4 %.

## Ideas
- `134-01.g1.g1.g1.b1.b1.d1.d1.d1_unrecovered-fall-short-three-days` (from F2, F4, F6): In a falling calm market, after a one-day fall that is sharp against the coin's usual daily move and that the coin has not recovered two days later, the further the coin's close two days after the fall sits below the fall day's own close (in usual daily moves), the larger the coin's fall over the next three days.
- `134-01.g1.g1.g1.b1.b1.d1.d1.d2_unrecovered-fall-after-mild-slide` (from F3, F4, F5): In a falling calm market, after a one-day fall that is sharp against the coin's usual daily move and that the coin has not recovered two days later, the further the coin's close two days after the fall sits below the fall day's own close (in usual daily moves), and the smaller the coin's fall over the three weeks before the fall day, the larger the coin's fall over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 098-01_choppy-calm-close-location-fade_1d
idea tested: 098-01_choppy-calm-close-location-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6350 USD
---
## Findings
- **F1:** On the explore half, choppy calm bars hold 487 cases on 4 coins (ADA 22, BTC 143, LTC 209, XMR 113). On these bars, close location graded the two-day fall more clearly than the one-day fall. Over the next two days, the top fifth of close location (0.82 to 1.00) gave a short excess of +3.07 % (day-clustered t 2.84, 49 cases, 40 days), against +0.18 % for the bottom fifth, with a Spearman of 0.17 over 244 non-overlapping cases. Over the next day, the top fifth gave +1.41 % (t 2.15), but the middle fifths did not climb in order (−0.17 %, +0.42 %, +0.16 %) and the Spearman was only 0.11 (486 cases).
- **F2:** Over the next two days, the short's excess gain rose almost steadily with the size of the last day's return. By fifth of the one-day return it was −0.11 %, +0.21 %, +1.05 %, +0.99 % and +2.83 %. The top fifth (one-day rise of 3 % to 26 %) had a day-clustered t of 3.15 (48 cases, 40 days), and the Spearman was 0.19 over 241 non-overlapping cases. Over the next day the same grading was flat (Spearman 0.08).
- **F3:** The three-day return graded the next-day short almost monotonically: by fifth, +0.30 %, +0.14 %, +0.38 %, +0.71 % and +1.00 % (top fifth t 2.06, Spearman 0.12). A short weighted by the three-day rise had a mean of +0.94 % (t 2.35, 341 days) over one day and +1.77 % (t 2.29, 170 days) over two days.
- **F4:** A high three-day rise and a high close in the day's range add up. The next-day short excess was +1.07 % when both were in their upper half, +0.60 % and +0.55 % when only one was, and −0.11 % when both were in their lower half (150, 88, 88 and 151 cases).
- **F5:** The three-day pattern was uneven across coins and years. On the top 40 % of three-day rises, the next-day short excess was +1.56 % on LTC (77 cases), +0.55 % on XMR (51) and −0.05 % on BTC (59); by year it was negative in 2020 (−0.21 %, 63 cases).
- **F6:** Choppy calm bars as a whole showed a short excess of +0.47 % a day (day-clustered t 2.05, 349 days) on the explore half. The tested idea's full-sample size (total move −0.13 % per case for the short) does not carry this regime-wide drift, so it is not a dependable edge on its own.
- **F7:** Other angles showed nothing that stands out once the many looks are counted:
- **F8:** The graded two-day moves (top fifth about 2.8 % to 3.1 % of excess, F1 and F2) are about eight times the 0.34 % cost of a trade. The tested one-day measure's unusual move (−0.07 %) was a fifth of that cost.

## Ideas
- `098-01.g1_calm-chop-up-day-fade` (from F2, F8): In a choppy calm market, the larger a coin's rise over the last day, the more it falls over the next two days.
- `098-01.g2_high-close-two-day-fade` (from F1, F8): In a choppy calm market, the higher a coin closes within its day's range, the more it falls over the next two days.
- `098-01.g3_stretched-high-close-fade` (from F3, F4, F5): In a choppy calm market, the larger a coin's rise over the last three days and the higher its last close sits in that day's range, the more it falls over the next one to two days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

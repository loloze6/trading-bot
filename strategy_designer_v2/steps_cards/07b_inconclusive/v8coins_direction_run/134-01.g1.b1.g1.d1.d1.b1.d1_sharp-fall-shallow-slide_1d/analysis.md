---
line: 7.b inconclusive
backtest: 134-01.g1.b1.g1.d1.d1.b1.d1_sharp-fall-shallow-slide_1d
idea tested: 134-01.g1.b1.g1.d1.d1.b1.d1_sharp-fall-shallow-slide
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2441 USD
---
## Findings
- **F1:** Every entry the book made carried the same forecast. All 14 entries had |forecast| 20.0, with a standard deviation of 0. Step 5's supporting check therefore had 0 cases above the median against 6 below, so it could not pass. That, not the main measure, is what made the result inconclusive: the weighted mean excess short return was +7.98 % with t 2.45 over 60 cases on 39 days.
- **F2:** The effect is on the side the idea predicts. In the explore half, on one non-overlapping case per 20-day cell, sharp unrebounded falls in falling calm were followed by an excess 20-day short return of +18.7 %. That is t 3.04 on 11 cases, with 82 % of cases positive. All such cases in calm markets show +14.9 % (t 3.27, 16 cases), and the 2 agitated cases lost −10.4 %.
- **F3:** The graded part works in falling calm when it is measured on the raw ratio rather than the saturated forecast. Cases above the median of fall / (1 + slide) earned +29.4 % against +9.7 % below (difference +19.7 %, Welch t 1.67, Spearman 0.46, 11 cases). In all falling markets the gap is +21.5 % (Welch t 2.21, 12 cases).
- **F4:** The grading comes mostly from how sharp the fall was. In falling calm, falls above the median earned +33.7 % against +6.1 % below (Welch t 3.05, Spearman 0.63). Slides deeper than the median earned less, +6.6 % against +28.7 % (Welch t −2.17). This opposes the brief's "the deeper the slide, the larger the fall" and supports the tested idea's direction.
- **F5:** The cases are few and concentrated. The 11 falling-calm cases come from LTC (4) and XMR (5), with 1 from XRP and 1 from DOGE. Seven of them fall in 2018. Many of the brief's coins (CRV, GRT, FIL, ALGO, AVAX, NEAR) have no falling-calm cases in this record, so more coins would add cases where the effect has barely been measured.

## Ideas
- `134-01.g1.b1.g1.d1.d1.b1.d1.b1_sharp-fall-shallow-slide-wider` (from F1, F2, F3, F5): In a falling, calm market, after a one-day fall that is sharp against the coin's usual daily move and is not followed by a rebound within two days, the sharper that fall is against how far the price slid in the two days after it (both in usual daily moves), the larger the coin's fall over the next twenty days.
- `134-01.g1.b1.g1.d1.d1.b1.d1.b2_sharper-unrebounded-fall-continues` (from F2, F4, F1): In a falling, calm market, after a one-day fall that is sharp against the coin's usual daily move and is not followed by a rebound within two days, the sharper that fall is in usual daily moves, the larger the coin's fall over the next twenty days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

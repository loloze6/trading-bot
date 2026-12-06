---
line: 7.b inconclusive
backtest: 067-01.g2_calm-chop-scaled-fall-continues_1d
idea tested: 067-01.g2_calm-chop-scaled-fall-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4048 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts, but the grading the idea claims is not there. The mean short-signed excess 7-day return is +1.66 % (t 2.04, 153 cases on 87 days), yet the larger-forecast half earns 0.20 % less than the smaller half. On the explore half, the four forecast quartiles from smallest to largest give +8.8 %, +0.2 %, +14.1 % and +0.7 % (29 cases), and the Spearman correlation of forecast size with the outcome is −0.19.
- **F2:** Pooling all seven grid offsets of choppy calm falling months (131 cases), the outcome rises and then falls with the size of the fall rather than growing with it. By quartile of the swing-scaled fall, from largest to smallest, the excess 7-day return is +4.1 %, +9.3 %, +11.8 % and +2.5 %. The 14-day return follows the same shape: +4.2 %, +18.6 %, +27.2 % and +4.0 %. So the largest falls for the coin's swing continue the least, which is the opposite of the idea's grading.
- **F3:** The plain 30-day fall does no better than the swing-scaled fall at grading the outcome. Across the seven grid offsets, the Spearman correlation of fall size with the outcome ranges from −0.36 to +0.35 for the scaled fall and from −0.30 to +0.34 for the plain fall. The larger-half minus smaller-half difference is negative on offsets 0 to 2 (−0.8 %, −8.7 %, −7.8 %) and positive on offsets 3 to 6 (+7.5 %, +4.1 %, +3.9 %, +4.4 %). Whether the grading appears depends only on which grid is chosen.
- **F4:** The continuation itself is broad. After a falling month, the mean short-signed excess return is positive:
- **F5:** Grading by the past week does not hold either. Within falling months, a past-7-day rise is followed by the largest further fall: the top quartile of the past week (+7.5 %) gives an excess of +12.2 %, against +5.0 % to +6.8 % for the other quartiles. But the sign of its correlation flips between grid offsets, from −0.52 to +0.40, so it is not a stable grading either.
- **F6:** The test could not have had more cases. In choppy calm, only BTC, LTC, XMR and ADA (one window) reached the regime with their full history, and the regime covers 12 % of the coins' days. The data available holds no further daily history for these coins, so the same idea on more data is not possible.

## Ideas
- No ideas: After a falling month in a choppy calm market the coin does keep falling over the next week (F4), but the size of the fall does not grade the move that follows: the largest falls continue least (F2), the grading's sign depends on the grid (F3), and no other measure of the fall grades it steadily (F5). The idea's graded claim is not in the data, and no part of the data or other horizon shows it, so no amended graded idea on the theme is supported.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

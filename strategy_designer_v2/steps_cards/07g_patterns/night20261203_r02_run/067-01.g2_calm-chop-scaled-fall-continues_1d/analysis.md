---
line: 7.g patterns
backtest: 067-01.g2_calm-chop-scaled-fall-continues_1d
idea tested: 067-01.g2_calm-chop-scaled-fall-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3837 USD
---
## Findings
- **F1:** On the non-overlapping 7-day grid, choppy calm bars fell more than their coin's normal drift almost regardless of the month's move: mean short-signed excess +4.03 % over 7 days, t 3.17, 70 cases. The excess was positive on all 4 coins (ADA +3.5 %, BTC +3.0 %, LTC +5.1 %, XMR +3.7 %) and in 7 of 8 windows (w10 −1.9 % on 3 cases the exception). So most of the book's edge is the regime's own downward drift in this sample, not a graded signal.
- **F2:** Inside choppy calm, the tested situation is barely graded. By 30-day swing-scaled return quintile, the excess runs from the largest falls to the largest rises at +6.9 % (t 2.10), +8.5 % (t 3.91), +4.6 % (t 2.16), −2.6 % (t −0.65) and +2.9 % (t 0.74). Spearman rho is −0.15 (p 0.31, 48 cases). The strategy's own forecast terciles give +7.4 %, +5.1 % and +2.5 % (rho −0.12, p 0.31, 70 cases), which points the idea's way but cannot be told from chance. This matches step 5's failed split (larger half −0.20 % against smaller half).
- **F3:** Distance below the 20-day high was the most graded angle, but it does not stand out among the 11 angles looked at. The deepest quartile (−31 % to −17 %) gave +9.3 % (t 3.12), against +1.0 % (t 0.44) for closes at or near the high, with rho −0.23 (p 0.079, 57 cases).
- **F4:** Narrow days (range against the 30-day swing) were followed by larger falls: lowest two quintiles +8.5 % (t 3.36) and +6.8 % (t 2.65), widest three +0.2 % to +3.1 %. The ranking is weak, rho −0.21 (p 0.15, 48 cases).
- **F5:** The remaining angles showed no monotone grading in choppy calm: the 7-day and 3-day scaled return, close location in the day's range, position in the 20-day range, distance above the 20-day low, volume against its 30-day mean, and the 10-day against 30-day swing ratio. All had |rho| ≤ 0.16 with p ≥ 0.24, and the volume quintiles alternated in sign (+8.7 %, −0.2 %, −1.6 %, +10.5 %, +3.4 %).
- **F6:** The weekday results are not usable. The 70 grid cases fall on only four weekdays, 43 of them on one, because the grid is fixed per window.

## Ideas
- No ideas: I looked at 11 angles plus weekday, coin and window. In choppy calm, the coins fell more than their usual drift on 70 cases (t 3.17), but that excess is not graded by any situation. The most graded angles, the distance below the 20-day high (rho −0.23, p 0.08) and day width (rho −0.21, p 0.15), do not stand out from chance after that many looks.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

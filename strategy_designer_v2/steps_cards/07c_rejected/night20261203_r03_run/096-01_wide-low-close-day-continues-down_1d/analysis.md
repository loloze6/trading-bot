---
line: 7.c no effect
backtest: 096-01_wide-low-close-day-continues-down_1d
idea tested: 096-01_wide-low-close-day-continues-down
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3995 USD
---
## Findings
- **F1:** The effect the idea claims is absent on the explore half. Over 5 days, rising calm down days on the plan's grid had a mean unusual move in the short direction of −0.37 % (t −0.42, 81 cases), and the step-5 verdict on all windows was +0.18 % (t 0.33, 494 cases, 325 days). Per case the unusual move is only 0.6 times the 0.30 % cost of a trade.
- **F2:** Over 1 to 3 days the market did the opposite of the idea. The widest third of these days by (high − close) / 30-day mean range moved −2.28 % in the short direction over 2 days (t −2.37) and −1.37 % over 3 days (t −1.36), so the price rose. The rank correlation between width and the short-side move was negative at 1, 2 and 3 days (−0.06, −0.18, −0.20).
- **F3:** The plan's 5-day horizon is the one place the grading points the idea's way, and it does not hold. On grid 0 the widest third moved +2.41 % short (t 1.56) and the narrowest −2.28 % (t −1.61), with a rank correlation of +0.19. Averaged over the five 5-day grid offsets, the top third by drop size against the usual daily move was −1.82 % (t −1.14), with a rank correlation of −0.12.
- **F4:** The largest drops (more than 1.5 times the coin's usual 30-day absolute daily move) behave the same way. Over 5 days on grid 0 they showed +5.63 % short (t 2.27), but on only 11 cases, 4 of them ETH/XMR moves near 12–15 %. Over 2 and 3 days the same bin showed −1.49 % (t −1.39, 42 cases) and −1.68 % (t −1.72, 25 cases), a rebound first.
- **F5:** Ordinary down days in rising calm rebound mildly. Drops under 1 usual daily move gave −1.36 % short over 5 days (t −1.35, 56 cases). All rising calm days gave −1.10 % short over 5 days (181 cases): the regime rises faster than the coin's normal drift (−0.73 % in the short direction), and that rise works against every short.
- **F6:** The brief's contrast with rising agitated markets is not there either. Down days in rising agitated markets showed −1.58 % short over 5 days (t −1.26, about 90 cases per offset), and their grading by drop size was flat (rank correlation +0.04). Neither regime shows a graded continuation of the decline.
- **F7:** The result is not driven by one coin or one year, and it is negative almost everywhere. Over 5 days the short-side move was BTC −0.25 % (29 cases), ETH −0.14 % (23), ADA −2.0 % (9), ZEC −2.0 % (9) and XMR +1.5 % (11). By year it was 2020 −1.51 % (44 cases) and 2021 −0.43 % (26), with only 2019 positive (+6.75 %, 7 cases).

## Ideas
- No ideas: In rising calm markets, wide low-closing down days are followed by a rebound over 1–3 days (F2, F4), and the regime's own rise works against every short (F5). The only sign of a graded 5-day decline flips with the sampling grid and rests on 11 cases (F3, F4), so the theme's short-side effect is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

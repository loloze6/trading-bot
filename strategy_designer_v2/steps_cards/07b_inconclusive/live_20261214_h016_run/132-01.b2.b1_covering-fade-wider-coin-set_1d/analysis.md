---
line: 7.b inconclusive
backtest: 132-01.b2.b1_covering-fade-wider-coin-set_1d
idea tested: 132-01.b2.b1_covering-fade-wider-coin-set
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4191 USD
---
## Findings
- **F1:** The test's own result points the predicted way but falls short of the bar: the short-direction excess 5-day move is +2.14 % with t 1.34 (51 cases on 45 days). The test already ran on all 19 coins and all four folds A to D on daily bars, so no more data is available to add cases to the same idea.
- **F2:** On the explore half, the 21 sharp-rally cases (one-day return at least 2 swings, choppy agitated; 20 days) show no steady fade across horizons. The short-signed excess move is +1.34 % at 1 day (t 1.27), -0.19 % at 2 days (t -0.12), -0.44 % at 3 days (t -0.20), +2.47 % at 5 days (t 1.02) and -1.32 % at 10 days (t -0.51). The 5-day reading is an isolated point, not a move that builds.
- **F3:** The volume gradient the theory relies on is absent. Among the 21 sharp rallies, the 5-day excess move is +1.75 % for light, +3.04 % for mid and +2.69 % for heavy volume, with Spearman of volume ratio against the move -0.15 (p 0.52). Among the 58 cases with a rally of at least 1 swing, the Spearman is 0.004 (p 0.98) and volume ratio times rally size gives 0.02 (p 0.86). This matches step 5's heavy-minus-light Welch t of 0.26.
- **F4:** The effect does not grow with the rally's size. Among the 21 sharp rallies, the largest third fades +0.09 % over 5 days, against +7.94 % for the smallest third, with Spearman of rally size against the move -0.34. Among the 58 cases of at least 1 swing, the bands give -1.14 % (1 to 1.5 swings, t -0.71), +1.74 % (1.5 to 2, t 1.04) and +1.16 % (2 or more, t 0.38), with an overall mean of +0.24 % (t 0.19).
- **F5:** No coin, year or close-location subset carries the effect clearly once the sample is widened. In the 58-case set:

## Ideas
- No ideas: The theme's effect is not in the data. The fade after sharp rallies in choppy agitated markets is not significant (t 1.34) on all the data available, it appears at the 5-day horizon only (F2), and it does not grow with volume (F3) or with the rally's size (F4). It also holds in no coin, year or close-location part of the data (F5), so neither more data nor a narrower version would give a clear answer.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

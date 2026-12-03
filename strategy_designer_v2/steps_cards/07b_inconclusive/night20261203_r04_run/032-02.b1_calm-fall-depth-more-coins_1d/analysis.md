---
line: 7.b inconclusive
backtest: 032-02.b1_calm-fall-depth-more-coins_1d
idea tested: 032-02.b1_calm-fall-depth-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3737 USD
---
## Findings
- **F1:** The tested result points the way the idea predicts but falls short of the bar, and there is no more data to add. Deepest third minus shallowest third over 3 days was -0.70 % with Welch t -1.80, on 644 against 644 grid cases. The test already used all 19 coins and folds A to D. Its size runs the other way: the unusual move is +0.31 % per case with t 0.81 over 464 days, a strength of 0.037. The total move of +0.11 % is about 0.3 times the 0.32 % cost of a trade.
- **F2:** The gradient is not graded by depth. In the explore half's falling calm cases, the 3-day return by depth quintile, deepest to shallowest, was -0.35 %, -0.27 %, -2.01 %, +0.25 %, +1.12 % (about 47 to 50 cases each). The spread comes from the shallowest quintile rising, not from the deepest falling more. The Spearman correlation of depth with the 3-day return is only 0.065.
- **F3:** The pooled difference comes from mixing coins, not from depth inside a coin. With terciles taken within each coin, deepest minus shallowest is -0.23 % with t -0.23 (84 cases), against -1.50 % with t -1.43 pooled.
- **F4:** The sign changes by coin and the effect is not clear in any one coin or year:
- **F5:** The weak deeper-falls-lower pattern is not specific to falling calm markets. Deepest minus shallowest over 3 days was -2.06 % (t -1.56) in choppy calm and -1.57 % (t -1.41) in rising calm, against -1.50 % (t -1.43) in falling calm. Only falling agitated reverses, at +2.54 % (t +1.56).
- **F6:** Changing the horizon does not give a clearer answer. In falling calm, deepest minus shallowest was:

## Ideas
- No ideas: The theme's effect is not in the data. With all available coins and folds already used, the depth effect disappears within each coin (F3), is not graded across quintiles (F2), changes sign between coins (F4), and is no stronger in falling calm than in other calm regimes (F5). No narrower case or horizon shows it clearly (F6).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

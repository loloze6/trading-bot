---
line: 7.b inconclusive
backtest: 114-03.g1_aged-downtrend-keeps-sliding_1d
idea tested: 114-03.g1_aged-downtrend-keeps-sliding
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5072 USD
---
## Findings
- **F1:** Step 5's slope of the 10-day excess return on the falling state's age points the way the idea predicts, but it is too small for this data to show. It is -0.0011 per forecast unit, with t -0.95 on 861 grid cases over 226 days. Its size is an unusual move of -0.70 % per case (t -0.68, 281 days), only -0.038 of the coin's usual 10-day move of 14.50 %.
- **F2:** The effect splits by agitation, so the agitated cases mask the calm ones. In the explore half, with age read as days since the falling state began, the 10-day excess return falls with age in calm falling bars: -7.2 % per 100 days, t -1.02, 82 cases, 45 days. In agitated falling bars it rises with age: +37.8 % per 100 days, t +2.51, 46 cases, 21 days. The same split holds at 5 days (calm t -0.93; agitated t +2.26) and at 20 days (calm t -0.90; agitated t +1.44).
- **F3:** Inside the calm falling bars, the 10-day excess return falls steadily from the youngest third of states to the oldest:
- **F4:** The market's own rise in falling bars drowns the unusual move:
- **F5:** The test ran on few coins and few cases, while more coins are available:
- **F6:** The brief's claim that rebounds are given back in young declines does not show. For states of 40 days or less, the next 10-day excess return rose with the prior 10-day return (slope +0.20, t 0.95, 81 cases). For older states the slope was -0.02 (t -0.16, 53 cases).

## Ideas
- `114-03.g1.b1_aged-downtrend-more-coins` (from F1, F5): In a falling market, the more days that have passed since the coin's falling state began, the larger its fall over the next 10 days.
- `114-03.g1.b2_aged-calm-downtrend-slides` (from F2, F3, F4): In a falling, calm market, the more days that have passed since the coin's falling state began, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

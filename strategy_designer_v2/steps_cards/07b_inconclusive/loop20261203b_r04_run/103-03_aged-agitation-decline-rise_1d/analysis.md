---
line: 7.b inconclusive
backtest: 103-03_aged-agitation-decline-rise_1d
idea tested: 103-03_aged-agitation-decline-rise
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3886 USD
---
## Findings
- **F1:** In the explore half, only LTC ran, and it gave just 33 regime cases on the 5-day grid. On them, the tested measure (the swing-above-median age, `agit_age`) has no slope on the 5-day excess return: 0.0018 % per 100 days, t 0.13, Spearman 0.04. It has none at 10 days either (t 0.05). So the pooled t of 1.45 in step 5 comes from coins and windows this half does not show, and it is weak.
- **F2:** The swing-above-median age mostly measures something other than a decline's age. It is −0.66 correlated with depth from the 90-day high and only 0.39 with the number of days the coin has been in falling agitated. Its top tercile (296 to 346 days) all falls in one window (w17), where the 5-day excess return was +2.4 %. The bottom tercile (23 to 48 days) earned +3.9 %, so the cases do not grade by this age.
- **F3:** The age of the falling agitated stretch itself, the brief's own situation, does grade the rise. That is the days in a row the coin has been in falling agitated, counted inside the window. Its slope on the 5-day excess return is +0.22 % per 100 days (t 1.63, Spearman 0.31), and on the 10-day one +0.33 % (t 1.88, Spearman 0.43). Its terciles move the 10-day excess from −3.7 % (1 to 14 days) to +7.3 % (15 to 28) and +6.5 % (29 to 53). With 33 cases this is suggestive, not proven.
- **F4:** The days in a row in a falling trend, which is nearly the same counter (0.98 correlated with the stretch's age), reach t 2.22 on the 10-day excess return (Spearman 0.46), against t 1.87 at 5 days and −0.22 at 3 days. The effect builds over a longer horizon than the plan's 5 days.
- **F5:** The book's gain per regime bar rises with the tested age: 2.8, 18.8 and 58.5 bps across terciles. But the coin's own next-day move rises too (3.0, 82.5 and 63.5 bps), and so does the mean position (0.10, 0.47, 0.62). The book's Sharpe edge (+0.32 over holding) comes mostly from holding more where the coin happened to rise, not from a graded timing effect.
- **F6:** Step 5's size is on the idea's side but cannot be told from zero: an unusual move of +0.75 % per 5-day case (t 0.91, over 85 days, strength 0.059), and a total move of +1.13 %. That is 2.4 and 3.6 times the 0.31 % cost of a trade. The test ran on 12 coins, of which ALGO, GRT, DOT and BCH have no data. BTC, ETH, LINK, UNI, AAVE, AVAX, SOL and NEAR are available but untested.

## Ideas
- `103-03.b1_aged-agitation-more-coins` (from F6, F1): In a falling, agitated market, the more days in a row a coin's 90-day swing has stayed above its past year's median, the larger its rise over the next 5 days.
- `103-03.b2_stretch-age-ten-day-rebound` (from F3, F4, F2): In a falling, agitated market, the more days in a row a coin has stayed in that falling, agitated state (its close below its 200-day mean and its 90-day swing above its past year's median), the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

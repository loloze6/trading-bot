---
line: 7.g patterns
backtest: 133-08.g1.b1_choppy-weekly-lead-more-coins_1d
idea tested: 133-08.g1.b1_choppy-weekly-lead-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4486 USD
---
## Findings
- **F1:** Across every lookback and horizon (lookbacks 1, 3, 7, 14 and 30 days; horizons 1, 3, 7 and 14 days), only one of 20 pooled cells passes |t| 2: the 7-day gap faded over 7 days, t 2.21 on 226 grid days, Spearman rho −0.14; the other 19 lie between t −0.90 and 1.53. Over this many cells, one pass is about what chance alone gives.
- **F2:** Split by trend, the 7-day-horizon fade is positive only in choppy markets: t 2.14, 2.47 and 2.53 for the 3-, 7- and 14-day gaps. In rising markets it lies between −0.94 and 1.77, and in falling markets between −0.50 and −0.04. This is the tested idea's own regime, not a new pattern.
- **F3:** The choppy effect sits in one period. On the 7-day gap over 7 days, windows w7–w12 read t −1.27 (38 cases) and w13–w18 read t 3.39 (170 cases). By year, 2018 reads t −1.08, 2019 −0.71, 2020 1.58 and 2021 3.09. Most of the evidence comes from one market phase.
- **F4:** Within choppy markets, calm looks stronger than agitated: on the 14-day gap over 7 days, t 2.80 against 1.08; on the 7-day gap over 7 days, t 2.31 against 0.79. This was picked from about 45 regime-by-horizon cells, and no single cell would stand out by chance alone at that count.
- **F5:** The choppy fade is graded but small. Spearman between the 7-day gap and the next 7-day relative return is −0.22 (p 0.001). The top gap quintile trails the others by −2.83 % and the bottom quintile leads them by +2.61 % over 7 days, about 40 cases each. The step-5 size is +0.44 % per case, only 1.3 times the 0.34 % trade cost.
- **F6:** The others' average past move against a coin's own next return gives r 0.11 to 0.17 at horizons of 7 and 14 days. These cases share the same days across coins, so there are only about 99 to 226 independent days, which puts the effective t under about 2. This is not separable from chance.

## Ideas
- No ideas: I scanned 20 lookback-horizon cells, three trend states, three agitation states, nine boxes, coins, years, regime age and window thirds. The only consistent pattern is the tested idea's own choppy fade (F2), which is concentrated in w13–w18 and 2021 (F3). Its calm-choppy narrowing (F4) and the market-momentum reading (F6) do not stand out from chance at this many angles. So no new idea rests on a finding that stands out.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.b inconclusive
backtest: 103-01.g2.d1_wide-cluster-lift-after-gains_1d
idea tested: 103-01.g2.d1_wide-cluster-lift-after-gains
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.2399 USD
---
## Findings
- **F1:** The tested effect points the way the idea predicts but is too small for this sample to show clearly. Step 5's slope t is 1.49 on 485 regime grid bars (306 with forecast > 0), with an unusual move of +0.98 % per case (t 1.49 over 207 days, strength 0.096). In the explore half it is the same: on 82 choppy-calm, positive-20-day grid bars the 3-day slope t is 1.74 (correlation 0.19).
- **F2:** The effect is graded but held up by its widest cases. By quintile of the 3-day/20-day range ratio, the 3-day excess return goes from −2.37 % (17 cases, ratio −0.30) to +2.35 % (17 cases, ratio +0.78), and the three middle quintiles sit between −0.48 % and +0.09 %.
- **F3:** The cases are few because few coins ran. Only 5 of the 12 coins have choppy-calm bars in the explore half, with 9 to 25 grid cases each. The slope is clear on XRP only (t 2.63, 25 cases); on BCH, ETH, XMR and ZEC it lies between −0.50 and 0.64.
- **F4:** The effect is mixed across periods. The mean 3-day excess return is +2.83 % in 2020 (40 cases) and −2.66 % in 2021 (37 cases), yet the slope is positive within 2021 (t 1.66). So the market's own moves in each year drown the graded part.
- **F5:** The positive 20-day return condition does not carry the effect; it only removes cases. Across all choppy-calm grid bars the 3-day slope t is 2.20 (146 cases) and the 1-day t is 2.60 (451 cases). With a negative 20-day return the slope still points the same way (3-day t 1.36, 64 cases).
- **F6:** The step 6 book already pays: Sharpe 0.77, Calmar 0.86, +26.9 % a year. The total move per case (+1.27 %) is 3.6 times the 0.35 % cost of a trade. Size does not limit this idea; the number of cases does.

## Ideas
- `103-01.g2.d1.b1_wide-cluster-more-coins` (from F1, F2, F3, F6): In a choppy, calm market, while the coin's 20-day return is positive, the wider the coin's average high-to-low range over the last 3 days against its average daily range of the past 20 days, the larger its rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

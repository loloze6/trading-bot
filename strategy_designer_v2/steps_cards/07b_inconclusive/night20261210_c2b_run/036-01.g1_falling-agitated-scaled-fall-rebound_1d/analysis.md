---
line: 7.b inconclusive
backtest: 036-01.g1_falling-agitated-scaled-fall-rebound_1d
idea tested: 036-01.g1_falling-agitated-scaled-fall-rebound
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.6272 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but stops short of the bar: the slope t is 1.40 on 410 grid cases, the mean excess 3-day return is +0.75 %, and the unusual move per case is +0.43 % (t 0.86 over 374 days, strength 0.051). In the explore half only 55 grid cases with a forecast above 0 remain, and their 3-day slope t is 0.64.
- **F2:** Which 3-day grid is used changes the answer, which shows how few cases there are. On falls in falling agitated markets, the slope of the 3-day excess return on the scaled fall has a t of 1.07 on offset 0 (47 cases), 3.40 on offset 1 (54 cases) and 0.77 on offset 2 (53 cases). All three slopes are positive.
- **F3:** The effect is graded at the top of the fall sizes.
- **F4:** The cases come from few coins and the regime holds about 11 % of the coins' days. In the explore half, the grid cases are ETH 17, LTC 21, XMR 11 and ATOM 6. Their per-coin slope t runs from -1.78 to +2.06, so no single coin carries a sample large enough to read.
- **F5:** Agitation matters as the brief says. After falls in falling calm markets the 3-day excess is -1.93 % (t -3.44, 168 cases) with a slope t of 0.70. In falling agitated markets it is +0.96 %, with a slope t of 1.07 to 3.40 depending on the grid.
- **F6:** Whether the rise keeps building after the first day is mixed.

## Ideas
- `036-01.g1.b1_scaled-fall-rebound-more-coins` (from F1, F2, F3, F4): In a falling, agitated market, the larger a coin's one-day fall against its 30-day daily swing, the larger its rise over the next three days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

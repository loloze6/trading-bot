---
line: 7.b inconclusive
backtest: 107-02.e2.e1.e1.e2.e1_absolute-straightness-ten-day-continuation_1d
idea tested: 107-02.e2.e1.e1.e2.e1_absolute-straightness-ten-day-continuation
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.3767 USD
---
## Findings
- **F1:** Step 5's main measure is on the side the idea predicts but short of the bar: a slope t of +1.53 on 172 independent cases, an unusual move of +2.30 % per 10 days (strength 0.133, t 1.54 over 186 days), with the top third at +3.35 %. This is too small for 172 cases to separate from zero, and the size is not the limit, since the total move per case is 12.9 times a trade's 0.32 % cost.
- **F2:** On the explore windows (w1 to w18) the same measure clears the bar. The forecast's slope on the 10-day excess return has t +2.46 on 79 grid cases, and the 10-day straightness itself has t +2.69 on 69 cases. So the effect is present but uneven between halves, as a weak effect is when it is read on few cases.
- **F3:** The effect is graded across the forecast's thirds. The 10-day excess return is −5.4 % in the low third (27 cases), +4.2 % in the middle (26) and +7.4 % in the high (26). The 5-day horizon shows the same order (−2.7 %, +5.2 %, +7.3 %).
- **F4:** Straightness carries the effect beyond the size of the past rise, which answers the brief's third falsifier. Regressed together on the 10-day excess return, straightness has t +2.88 and the 10-day return t −1.37 (their correlation is 0.71). The 10-day return alone has t only +0.91.
- **F5:** The slope is positive in the coins with the most cases, but only XRP is clearly separate from zero. It has t +0.98 for BTC (34 cases), +1.35 for ETH (28) and +3.59 for XRP (6). ZEC is the only negative coin (−0.32, 5 cases), and ATOM, BCH and DOGE have 1 to 4 cases each. Rising calm covers only 12 % of the coins' days, so each coin adds few cases, and more coins is the way to more cases.
- **F6:** The horizon is not the problem. The forecast's slope t is +2.11 at 5 days, +2.46 at 10 days and +1.86 at 20 days on the explore half, so 10 days is where the effect is clearest.

## Ideas
- `107-02.e2.e1.e1.e2.e1.b1_straightness-continuation-more-coins` (from F1, F2, F3, F5): In a rising, calm market, the straighter a coin's climb over its last 10 days (its 10-day net return as a share of the sum of its 10 absolute daily moves, read as it is and not against the coin's own recent paths), the more the coin rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

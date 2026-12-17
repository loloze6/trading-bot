---
line: 7.b inconclusive
backtest: 133-03.b1.b2_broken-tested-low-ten-days_1d
idea tested: 133-03.b1.b2_broken-tested-low-ten-days
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4160 USD
---
## Findings
- **F1:** The test's main measure is on the idea's side: the unusual 10-day fall averages +1.55 % (t 2.23, 690 cases, 511 days). It fails only on the grading: the slope of the fall on the touch count is -0.0082, and in the explore half it is -0.015 (t -1.46, Spearman -0.12).
- **F2:** In the explore half, all of the effect sits in breaks of lows touched exactly 3 times, with a further fall of +3.69 % (t 2.58, 109 cases, 100 days). Lows touched 4 times give +3.10 % (t 0.84, 23 cases), 5 times -2.72 % (t -0.71, 13 cases) and 6 or more +0.25 % (t 0.07, 14 cases). The brief's grading "the more tests, the larger the break" is reversed, not just weak.
- **F3:** The effect is graded by how far the close still sits above its lowest low of the past 20 days. Breaks made while the close is 14 % or more above that low fall +4.98 % (t 1.90, 39 cases). Breaks at or under that low fall +0.23 % (t 0.08, 41 cases). The slope of the further fall on (20-day low / close - 1) is -0.26 (t -2.35, 159 cases).
- **F4:** The same reading holds on the prior 5-day return: the higher the coin rose over the 5 days before the break, the larger the fall (slope +0.28, t 2.35, 156 cases). In the later years, cases nearest a fresh 20-day low reverse (-1.22 %, t -0.43, 26 cases), while those furthest above it fall +5.73 % (t 1.86, 33 cases). So the follow-through belongs to breaks after a rebound, not to breaks at the end of a slide.
- **F5:** Much of the unusual move is the coin's normal drift failing to arrive, not a fall. Before removing drift, the explore-half 10-day move after a break is +0.28 % (t 0.22, 159 cases) against +2.78 % (t 2.10) after removing it. On the full test the total move is +0.54 %, only 1.6 times the 0.33 % cost of a trade.
- **F6:** The effect builds only by the plan's horizon of 10 days: +0.04 % at 3 days (t 0.06), +0.52 % at 5 days (t 0.66), +2.78 % at 10 days (t 2.10), +2.97 % at 20 days (t 1.42).
- **F7:** No single regime carries the effect: choppy +3.4 % (t 1.22, 44 cases), falling +2.1 % (t 1.14, 73 cases), rising +3.2 % (t 1.37, 42 cases). Among coins it is concentrated in ETH (+7.5 %, t 3.64, 24 cases), against LTC +1.0 % (t 0.65) and XMR -0.7 % (t -0.30).

## Ideas
- `133-03.b1.b2.b1_broken-low-after-rebound` (from F1, F2, F3, F4, F5): When a coin closes below a low it had bounced from several times over the past 90 days, it keeps falling over the next 10 days, and the higher its close still sits above its lowest low of the past 20 days, the larger the further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.c no effect
backtest: 133-04.c1_lone-fall-rebounds-falling_1d
idea tested: 133-04.c1_lone-fall-rebounds-falling
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4721 USD
---
## Findings
- **F1:** The test found no effect. Over all windows, the forecast>0 cases earned −0.11 % excess over 5 days (t −0.11, 217 cases, 118 days), and the slope on the forecast was −0.004. The explore half alone looked positive: falling-regime forecast>0 cases earned +4.7 % (t 1.88, 46 cases, 37 days). So the check half, about 171 cases, pulled the result to zero or below, and the rebound is not stable across periods.
- **F2:** The lone falls that looked positive rest mostly on breadth read from very few coins. In the falling regime, 262 of 427 five-day grid cases had at most 2 other coins with a valid 3-day return. With at least 3 others, only 14 lone falls remain (+6.0 %, t 1.61, 13 days), 7 of them in 2020–2021.
- **F3:** The rebound is not graded by fall depth or by how far the coin moved alone. In the falling regime, the correlation between the 5-day excess return and the coin's 3-day move net of the other coins' mean was −0.05 (t −1.07, 400 cases). By quartile of that relative move, the 5-day excess ran +0.2 %, +1.3 %, +0.7 % and −1.8 %, with no t above 0.9.
- **F4:** In a rising market, broad falls continued instead of reverting. When the coin fell over 3 days with more than two thirds of the other coins also down, its next-5-day excess return was −3.2 % (t −1.67, 134 cases, 66 days). The same direction shows across all known regimes, at −1.3 % over 5 days (t −0.93, 408 cases) and −2.6 % over 10 days (t −0.92).
- **F5:** In a choppy market, broad rises were given back, which is the brief's own reversal claim on the rising side. When the coin rose over 3 days with at most a third of the others down, its next-5-day excess was −3.4 % (t −1.81, 101 cases, 47 days). The same situation continued in a rising market (+4.6 %, t 1.35, 156 cases) and did nothing in a falling one (−0.2 %, t −0.20).
- **F6:** Lone moves did not carry on in the falling regime. Lone rises (at most a third of the others up, so more than two thirds down) earned +2.2 % (t 1.28, only 18 cases). Lone rises were −0.6 % on the "few fell" split (t −0.59, 167 cases). In choppy markets, lone falls with at least 3 others measured turned negative, at −3.3 % (t −1.42, 19 cases).

## Ideas
- `133-04.c1.c1_broad-rise-fades-choppy` (from F5, F6): In a choppy market, when a coin has risen over the last 3 days together with most of the run's other coins, it gives back part of that rise over the next 5 days. The give-back is larger the larger the share of other coins that rose with it.
- `133-04.c1.c2_broad-fall-extends-rising` (from F4, F1): In a rising market, when a coin has fallen over the last 3 days together with most of the run's other coins, it keeps falling over the next 5 days. The further fall is larger the larger the share of other coins that fell with it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

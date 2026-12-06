---
line: 7.b inconclusive
backtest: 097-01.b1_sharp-fall-continues-more-coins_1d
idea tested: 097-01.b1_sharp-fall-continues-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3753 USD
---
## Findings
- **F1:** The test's own result is on the idea's side but cannot be told from zero, and its gradation runs the wrong way. The unusual 10-day move per short case is +1.32 % (t 1.22, 360 cases on 251 days), and the slope on |forecast| is -0.0018. In my replication on the explore windows (135 cases, 112 days), the deepest forecast quartile (11.2 to 20) has an unusual move of -2.6 % (t -0.96), against +0.5 %, +2.7 % and +3.6 % for the three shallower quartiles.
- **F2:** Measured directly on the scaled 3-day fall, a deeper fall is followed by a rebound, not a longer decline. Cases with a scaled fall below -1 have a 10-day short-side unusual move of -4.5 % (t -1.25, 15 cases) and -1.0 % (8 cases), against +0.8 % and -1.7 % for shallower falls. The slope on depth is -0.010 (t -0.25) at 10 days and -0.043 (t -0.78) on the plain 10-day grid.
- **F3:** The small positive unusual move comes from removing the coins' normal rise, not from any decline. The total move a short earned per case is -0.14 % in the verdict and -1.8 % in my replication. On the plain grid, 10 days after a 3-day fall the short-side unusual move is +0.1 % (t 0.04, 47 cases), so falls in this regime do not continue beyond the drift.
- **F4:** What does show in rising agitated markets is the opposite side. After a 3-day rise the coin keeps rising beyond its drift: the short-side unusual move is -5.4 % over 10 days (t -1.99, 67 cases), -2.9 % over 5 days (t -2.65, 141 cases) and -1.5 % over 3 days (t -2.34, 227 cases). This is a long effect, outside this research's short side.
- **F5:** No part of the data holds the effect clearly. By coin, only XRP is positive with some weight (+11.3 %, t 1.86, 14 cases) and ZEC is +4.6 % (t 0.78), while BTC (-1.1 %, 60 cases), ETH (-0.9 %) and XMR (-0.7 %) are slightly negative. By year, 2017 is a significant rebound (-7.8 %, t -2.41, 29 cases), while 2018 and 2019 are positive on only 14 cases together.
- **F6:** No other horizon rescues the idea. On the same cases, the unusual move is -0.5 % (t -0.46) at 3 days and -0.0 % (t -0.02) at 5 days. The 5-day forecast quartiles alternate in sign (+0.6 %, -3.3 %, +2.1 %, +0.5 %).

## Ideas
- No ideas: The theme's effect is not in the data. The test already used every coin and fold, sharp 3-day falls in rising agitated markets do not extend beyond the coins' drift at any horizon (F3, F6), deeper falls rebound rather than decline further (F1, F2), and no coin or period shows it on enough cases to test (F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

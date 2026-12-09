---
line: 7.g patterns
backtest: 115-01_choppy-deep-below-high-slides_1d
idea tested: 115-01_choppy-deep-below-high-slides
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4861 USD
---
## Findings
- **F1:** In choppy markets, 10-day returns after closes at least 12 % under the 30-day closing high fell below the coin's drift at every depth bin. The three deep bins gave -7.5 % (t -2.41, 46 cases, 21 days), -6.1 % (t -2.06, 23 cases, 17 days) and -6.7 % (t -2.95, 25 cases, 21 days). Closes within 12 % of the high showed nothing: +4.6 % (t 1.15) and +0.0 % (t 0.01).
- **F2:** The same choppy grid is graded across the whole range: the Spearman correlation of depth with the 10-day excess return is 0.26 (185 cases, p 0.0003). It is about equal in agitated (0.27, p 0.026) and calm (0.25, p 0.030) choppy bars.
- **F3:** Depth scaled by the coin's own 30-day swing (depth over the daily standard deviation × √30) is also graded in choppy markets. From deepest to shallowest the excess returns are -15.4 % (7 cases), -7.5 % (t -2.40, 28 cases, 16 days), -3.3 % (t -1.27, 54 cases), -0.3 % (t -0.17, 80 cases) and +1.8 % at the high.
- **F4:** Choppy calm carries the clearest grading. The deepest per-coin depth quintile gives -9.6 % (t -3.68, 13 cases, 7 days), the next quintiles -4.7 % and -7.4 % (t -1.94), and the shallowest quintiles -1.3 % and +1.5 %. The deepest quintile in choppy agitated gives -5.8 % (t -1.63) with no clean ordering beyond it.
- **F5:** The same depth in falling markets carries no fall: the deepest quintile gives -0.3 % (t -0.07, 69 cases), as the brief predicts. In choppy markets that quintile gives -7.4 % (t -2.45, 55 cases, 23 days).
- **F6:** The book lost where the bars show the fall. Its own forecast's deepest bin (-20 to -10) carries -7.6 % excess (t -2.44, 55 cases). But the book's short positions in choppy agitated bars lost -0.16 % per coin-bar (t -2.04, 810 bars), the coin rising +0.66 % on the next day while short (527 bars). In choppy calm the book's gain was +0.04 % (t 0.51).
- **F7:** The choppy deep effect sits in the later windows. The deepest quintile gives -9.8 % in w10-18 (t -2.51, 30 cases, only 10 days) against +0.3 % in w1-9 (11 cases, 10 days). Its sign holds on 9 of 10 coins (BCH -10.1 % t -3.31, ZEC -12.7 % t -3.81, ADA -21.0 %; BTC -0.1 %).
- **F8:** Next-day returns after Tuesday, Thursday and Friday bars averaged +0.54 %, +0.57 % and +0.62 % (t 3.07, 3.64, 4.51, about 1,550 bars each). Other weekdays ranged from +0.06 % to +0.20 %. The gap is strong in w10-18 (+0.76 %, t 6.86) and absent in w1-9 (+0.16 %, t 1.02). It cannot be graded and partly repeats the held late-week idea 045-01, so I propose no idea from it.

## Ideas
- `115-01.g1_swing-scaled-choppy-depth-slide` (from F1, F2, F3, F5, F7): In a choppy market, the further a coin's close sits below its highest close of the past 30 days, measured in units of the coin's own typical 30-day swing, the larger its fall over the next 10 days.
- `115-01.g2_calm-chop-depth-slide` (from F2, F4, F6): In a choppy, calm market, the further a coin's close sits below its highest close of the past 30 days, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

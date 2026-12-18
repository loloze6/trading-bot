---
line: 7.c no effect
backtest: 133-03_lone-rise-continues_1d
idea tested: 133-03_lone-rise-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4073 USD
---
## Findings
- **F1:** The tested lone rise did not continue: on the plan's grid the mean 5-day excess return was -0.40 % (t -0.50, 617 cases on 213 days); the idea's size was -0.46 % per case (t -1.19, 817 days), and the total move of +0.26 % was below the 0.33 % cost of one trade.
- **F2:** The breadth of the market did not grade the 5-day excess return of coins that rose over 3 days. By breadth quintile from most fallen to most risen it was +2.06 % (t 1.20, 145 cases), +5.49 % (t 1.43), +0.20 %, -6.27 % (t -2.37, but on only 23 days) and +0.42 %. The correlation of excess return with negated breadth was only 0.04 in rising markets and 0.10 elsewhere.
- **F3:** The lone rise continued only in a rising trend. There the excess was +4.68 % over 5 days (55 cases, 37 days, t 1.36) and +10.8 % over 10 days (27 cases), against +2.68 % and +4.19 % for broad rises in the same trend. In choppy markets the lone rise gave -0.46 % at 5 days and -4.74 % at 10 days, and in falling markets +0.91 % at 5 days.
- **F4:** The lone-rise-in-rising cases were not stable across windows: positive in w4 to w6 (+12.6 %, +19.7 %, +18.2 %, 20 cases) and w15 to w16, and negative in w7 (-25.0 %) and w17 (-15.8 %, 5 cases).
- **F5:** Broad rises reversed outside a rising trend. In non-rising markets, coins whose 3-day rise came with the highest third of breadth lost 3.40 % excess over 5 days (t -1.96, 136 cases, 42 days), against +0.75 % for the lowest third (t 0.60). Broad rises in choppy markets averaged -2.69 % (137 cases), against +2.68 % in rising markets.
- **F6:** Lone falls followed the trend rather than continuing. Falls made while most coins rose gave -4.27 % excess over 5 days in rising markets (66 cases) and +3.56 % in falling markets (50 cases). Down-moves showed no breadth gradient: by breadth quintile -2.47 %, -1.29 %, +5.58 %, -1.08 % and +0.88 %, all |t| < 1.3.

## Ideas
- `133-03.c1_broad-rise-fades-in-chop` (from F5, F2, F1): In a choppy market, when a coin has risen over the last 3 days together with most of the run's other coins, it gives back part of that rise over the next 5 days, and the give-back is larger the larger the share of coins that rose with it.
- `133-03.c2_lone-rise-in-uptrend` (from F3, F4, F1): In a rising market, when a coin has risen over the last 3 days while the run's other coins were split or mostly fell, it keeps rising over the next 10 days, and the further rise is larger the bigger its 3-day rise and the smaller the share of coins that rose with it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

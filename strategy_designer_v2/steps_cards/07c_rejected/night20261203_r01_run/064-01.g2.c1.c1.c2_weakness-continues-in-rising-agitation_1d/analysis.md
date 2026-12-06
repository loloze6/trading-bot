---
line: 7.c no effect
backtest: 064-01.g2.c1.c1.c2_weakness-continues-in-rising-agitation_1d
idea tested: 064-01.g2.c1.c1.c2_weakness-continues-in-rising-agitation
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4126 USD
---
## Findings
- **F1:** The market did the opposite of the idea on the strong side, not the weak side. In rising agitated grid cases, the top quartile of nearness to the 30-day high (drawdown closest to 0) rose more than the coin's normal drift. The short-side excess was -6.55 % over 5 days (t -2.59, 52 cases on 40 days) and -2.70 % over 3 days (t -2.59, 88 cases on 68 days). The top 10-day-return quartile gave -2.72 % over 3 days (t -2.09, 105 cases, 71 days). So a strong rising coin keeps rising, and shorting it loses.
- **F2:** On the weak side the continuation exists but is small. The deepest 10-day-fall quintile (falls of 8.8 % to 48 %) gave a short-side excess of +2.26 % over 1 day (t 2.23, 51 cases), +3.85 % over 3 days (t 2.37, 51 cases), +2.91 % over 5 days (t 1.49) and +4.22 % over 10 days (t 1.91). With cases of one day summed, the deepest 10-day-return quartile gave only +0.80 % at 1 day (t 1.19, 215 days) and +1.26 % at 3 days (t 0.69, 71 days).
- **F3:** The test missed the weak side mainly through its grading, not through its sign. The step-5 size of the unshortened short cases is +1.48 % per 5 days (t 1.84, 251 days). But the larger half of |forecast| earned +1.62 % against +3.45 % for the smaller half (49 cases each). The |forecast|-weighted main measure therefore fell to +0.26 % (t 0.22, 169 case-days).
- **F4:** The forecast measures the 10-day fall against the coin's own recent 10-day moves, and that grades worse than the raw fall. At 5 days, the most negative quartile of the 10-day return scaled by its 30-day swing gave +1.20 % (t 0.57). The raw 10-day-return quartile gave +2.41 % (t 0.93), and the raw quintile +2.91 % (t 1.49).
- **F5:** The short gain after a 10-day fall is carried by a few coins and years. By coin at 5 days: XRP +8.8 % (t 2.03, 14 cases), ZEC +6.3 % (t 1.34), BTC +2.2 % (t 1.13), ETH -1.3 %, XMR +0.3 %. By year: 2017 -1.0 %, while 2018 to 2021 were +2.3 % to +12.7 %, none with t above 1.8.
- **F6:** The brief's volume situation points to the long side, not the short. The quintile where 30-day volume shrank most against the prior 30 days gave a short-side excess of -8.1 % over 5 days (t -2.00, 25 cases) and -17.3 % over 10 days (t -2.35). The quintile where volume grew most gave only +1.9 % (t 0.67) and +5.0 % (t 1.08). So shorting after grown volume is not supported here.

## Ideas
- `064-01.g2.c1.c1.c2.c1_deep-dip-falls-further-shortly` (from F2, F3, F4, F1): In a rising, agitated market, the more a coin has fallen in percent over its last 10 days, the more it falls over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

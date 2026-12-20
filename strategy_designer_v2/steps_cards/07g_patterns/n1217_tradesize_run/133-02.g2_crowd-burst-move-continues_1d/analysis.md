---
line: 7.g patterns
backtest: 133-02.g2_crowd-burst-move-continues_1d
idea tested: 133-02.g2_crowd-burst-move-continues
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4474 USD
---
## Findings
- **F1:** The tested effect sits almost entirely on the long side. On the 10-bar grid, cases with a positive forecast (a crowd-burst rise) had a mean signed excess of +14.4 % (t 2.58, 79 cases). Cases with a negative forecast (a crowd-burst fall) had +1.3 % (t 0.34, 58 cases), which cannot be told from 0.
- **F2:** The continuation after a crowd-burst rise lives mostly in a rising market. The raw 10-day excess after a three-day rise with trade count above norm and size below norm was +26.7 % in a rising trend (t 2.49, 31 cases on 18 days). It was +6.1 % outside it (t 1.03, 39 cases on 27 days). Over all grid bars, the crowd-burst rise gave +15.3 % (t 2.43, 70 cases on 35 days); every other combination of crowd and direction was between -5.1 % and -1.0 %, each with |t| under 1.6.
- **F3:** By regime, crowd-burst cases earned in the rising cells: rising agitated +33.9 % (t 1.57, 15 cases), rising calm +12.7 % (t 1.21, 10 cases), rising unknown +13.4 % (t 1.65, 21 cases). In the falling cells they earned -1.2 % to +1.1 % (|t| ≤ 0.31). The top trade-count quintile showed the same split: rising agitated +52.1 %, rising unknown +13.9 % (t 1.73), and every falling cell between -0.5 % and +5.4 %.
- **F4:** Among all three-day rises, the 10-day excess fell steadily with the average trade size against its 30-day norm. The lowest size tercile gave +12.2 % (t 2.10, 85 cases on 44 days), the middle +0.9 % (t 0.33), and the highest -2.6 % (t -1.16).
- **F5:** Among three-day rises, the trade-count excess adds to the size shortfall. High count with the lowest size gave +19.5 %, the middle count with the lowest size +13.8 %, and the lowest count with the lowest size -2.5 %; the highest size tercile was negative at every count level, from -1.3 % to -3.6 %. Within crowd-burst rises, the top tercile of the combined count-and-size score gave +29.9 % (t 2.31, 23 cases on 18 days), against +11.7 % for the bottom tercile.
- **F6:** The book's gain is late in the week. Its daily return was +0.28 % on Saturdays (t 3.01, 995 days), and the position's gain on Friday's decision bar was +0.27 % (t 2.40). These are 2 of 7 weekdays, near the 2.0 to 3.0 range chance gives across that many cuts, and the map already holds a "rising market late week gain" book (045-01). So this is not a new pattern.
- **F7:** Without the crowd condition, a three-day rise alone does not continue. The raw excess was -1.0 % (t -0.48, 185 cases) for rises without a crowd burst. By three-day-move quintile over all grid bars the excess ranged from -4.5 % to +5.9 %, none of the positive quintiles reaching t 1.5. So what continues is the crowd-burst rise, not a rise in general.

## Ideas
- `133-02.g2.g1_rising-crowd-burst-rise-continues` (from F1, F2, F3, F5): In a rising market, a coin's three-day rise made while its number of trades is above its own 30-day norm and its average trade size is below its own norm keeps rising over the next 10 days. The larger the trade-count excess and the trade-size shortfall together, the larger the further rise.
- `133-02.g2.g2_small-trade-rise-continues` (from F4, F5, F7): A coin's three-day rise made while its average trade size over those three days is below its own 30-day norm keeps rising over the next 10 days. The further the trade size falls below its norm, the larger the further rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.b inconclusive
backtest: 126-02.e3.e1_heavy-day-move-size-continues_1d
idea tested: 126-02.e3.e1_heavy-day-move-size-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.2360 USD
---
## Findings
- **F1:** The test's result is on the side the idea predicts but short of the bar. The slope of the 5-day unusual move on the scaled rise is +0.0033 with t 1.22 (112 cases, 104 days). The cases' mean unusual move is +3.33 % (t 2.08), which is 0.253 of a usual 5-day move and 10.4 times the 0.32 % cost of a trade.
- **F2:** Too few cases is the main limit. My rebuild finds 43 heavy-volume up-day cases on 37 days, against 185 ordinary-volume up-day cases. Spread over terciles of the day's scaled rise, that is about 14 cases each. The terciles still rise in the predicted order (-2.4 %, +2.6 %, +3.3 % unusual move; t -0.77, 0.41, 1.29), but the heavy-only slope on the scaled rise has t 0.92 on 43 cases.
- **F3:** The grading by the day's rise shows clearly once more cases enter. Across all 228 up days in rising calm, the slope of the 5-day unusual move on the scaled rise is +0.029 with t 2.20, and the slope on log volume ratio is +0.033 with t 2.19. The volume-ratio quintiles run from -3.0 % (t -1.65) in the lightest to +2.7 % and +1.4 % in the two heaviest.
- **F4:** The heavy-day effect is mixed by coin and year, which is what a small sample does. ETH has 14 heavy cases at +9.8 % (t 1.71), while LTC has 6 at -10.1 % (t -2.29). By year, 2017 has 9 cases at +14.5 % and 2021 has 6 at -5.6 % (t -2.22). No single coin or year has enough cases to carry the result.
- **F5:** More data is available on the same bar size and folds. The test ran only 9 coins in the explore half (ALGO, TRX and DOGE in 1 to 2 windows each). Coins with daily data in the folds that the test did not use include BTC, XRP, ADA, LINK, UNI, SOL, AVAX, NEAR and INJ. These would multiply the heavy-volume up days in rising calm that the slope needs.

## Ideas
- `126-02.e3.e1.b1_heavy-day-move-more-coins` (from F1, F2, F3, F5): In a rising, calm market, on an up day traded on unusually heavy volume against the coin's own 30-day average, the larger that day's rise against the coin's usual daily swing over the past 30 days, the larger the coin's rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

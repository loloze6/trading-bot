---
line: 7.b inconclusive
backtest: 133-08.g1.b1_choppy-weekly-lead-more-coins_1d
idea tested: 133-08.g1.b1_choppy-weekly-lead-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5597 USD
---
## Findings
- **F1:** The test's result is on the side the idea predicts but short of the bar: the forecast-weighted relative return averages +0.207 with t 1.80 over 330 grid days and 880 cases. In the explore half, the same choppy 7-day gap over 7 days fades with a mean of +1.46 % and t 2.52 over 110 days, and the strategy's own forecast weighting gives t 2.92.
- **F2:** The effect lives in the choppy regime the idea names. The 7-day fade there has t 2.52, against t 0.74 in falling markets and t 1.51 in rising ones; with the gap scaled by volatility, falling calm (-0.30 %, t -0.93) and falling agitated (-0.18 %, t -0.39) are even slightly the wrong way.
- **F3:** The effect is graded as the idea says. In choppy markets the fade by gap-size quartile is -0.66 %, +1.01 %, +3.37 % (t 2.92) and +2.16 % (t 1.95), and by volatility-scaled gap quartile +0.02 %, -0.36 %, +2.04 % and +3.07 %.
- **F4:** Both sides carry it about equally: laggards caught up by +1.42 % (t 1.97, 75 days) and leaders gave back +1.50 % (t 1.84, 78 days). The effect is not one-sided.
- **F5:** The plan's 7-day horizon is where it shows. With a 7-day gap in choppy markets the fade has t 0.66 over 1 day, 2.03 over 3 days, 2.52 over 7 days, 0.34 over 14 days and 0.41 over 28 days. The horizon is not the reason the result is unclear.
- **F6:** The evidence is thin and uneven across periods and coins.
- **F7:** The size is small and uncertain. The unusual move is +0.44 % per case (t 1.02 over 701 days), 0.037 of a usual 7-day move of 14.49 %. That is only 1.3 times the 0.34 % cost of a trade, so the book's Calmar of 0.011 and Sharpe 0.25 below holding follow. More cases are needed before the effect's real size can be told from zero.

## Ideas
- `133-08.g1.b1.b1_choppy-weekly-lead-fade-broader` (from F1, F2, F3, F4, F6): In a choppy market, a coin whose 7-day return has run further ahead of the average 7-day return of the other coins in its market gives that lead back against them over the next 7 days, and one that has fallen further behind them catches up. The wider the 7-day gap either way, the larger the move back.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

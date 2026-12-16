---
line: 7.b inconclusive
backtest: 133-04_absorbed-supply-drift-fall_1d
idea tested: 133-04_absorbed-supply-drift-fall
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3717 USD
---
## Findings
- **F1:** The 3-day horizon the plan tested is where the effect is weakest. On the explore half's non-overlapping 3-day cases in rising calm with the 10-day return up, the slope of excess return on the 10-day down-day volume share has t -0.50 (199 cases), and on the share standardised against its own past 60 days t -0.93 (173 cases). This is weaker than step 5's -1.64 on all windows. It is on the predicted side but short of -2.
- **F2:** Over 10 days the same slope is steeper and clearer, so the test measured the idea at the wrong horizon. On the raw share the slope is -0.36 with t -2.33 (56 cases); on the standardised share t is -1.98 (49 cases). The quartiles of the share are monotonic: mean 10-day excess return +11.8 %, +1.9 %, +0.03 % and -1.6 % from the lowest to the highest share, and the coin is up in 86 %, 57 %, 64 % and 43 % of cases.
- **F3:** The 5-day horizon points the same way but less clearly. The slope has t -1.71 on the raw share (118 cases) and t -2.03 on the standardised share (103 cases). The highest-share quartile averages -0.9 % excess and is up 40 % of the time, against +4.0 % and 70 % for the lowest quartile.
- **F4:** At 3 days the quartiles are not graded. Mean excess is +0.32 %, +2.31 %, -0.32 % and +0.29 % from the lowest to the highest share. So the 3-day result mixes the signal with noise rather than measuring a graded effect.
- **F5:** Much of the effect is the market's own rise in this situation, which drowns it. Mean excess over the coin's drift is positive in the situation at every horizon: +0.66 % at 3 days (t 1.12) and +3.0 % at 10 days (t 1.34). Most of the grading comes from low-share cases rising more, not from high-share cases falling.
- **F6:** Over 3 days the effect is not steady across periods or coins. The yearly slopes are negative in 2016, 2019 and 2020 (t -0.98, -0.06, -0.80) but positive in 2021 (t +0.94). BTC (t -0.61, 101 cases) and XMR (t -1.48, 33 cases) point the predicted way, while TRX is the other way (t +1.31, 11 cases).
- **F7:** All the data was already used. The test ran all four folds on the brief's 12 coins, so it cannot be repeated on more data. The 3-day move is also too small for the cost. Per case the unusual move is -0.52 % (t -1.28) and the total move -0.96 %, against a cost of 0.30 % per trade. A longer horizon is where a larger move per case would come from.

## Ideas
- `133-04.b1_down-volume-share-ten-day-fall` (from F2, F1, F4, F5, F7): In a rising, calm market, when a coin's 10-day return is still up, the larger the share of that period's volume traded on its down days, the more its price falls over the next 10 days.
- `133-04.b2_down-volume-share-five-day-fall` (from F3, F1, F4, F7): In a rising, calm market, when a coin's 10-day return is still up, the larger the share of that period's volume traded on its down days, the more its price falls over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

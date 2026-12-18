---
line: 7.b inconclusive
backtest: 133-08.g1_choppy-weekly-lead-given-back_1d
idea tested: 133-08.g1_choppy-weekly-lead-given-back
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.3771 USD
---
## Findings
- **F1:** On the predicted side but below the bar. Step 5's main measure is +0.78 % per case with t 1.65, over 880 cases on 330 days. On the explore windows alone, my rebuild of the same measure gives +2.25 % with t 2.86, over 237 cases on 110 days. The signed fade at a 7-day lookback and a 7-day horizon is +1.42 % with t 2.16, over 237 cases on 110 days. The effect points the right way and only lacks the evidence to clear t 2.
- **F2:** The effect grows with the width of the gap, as the idea says. In the smallest gap quartile the fade is -0.85 % (t -0.78, 60 cases). It is +0.53 % in q2 (t 0.44), +3.50 % in q3 (t 2.78) and +2.53 % in q4 (t 2.07), with about 59 cases each.
- **F3:** Both sides fade. Leaders give back +1.69 % (t 1.97, 115 cases) and laggards catch up +1.16 % (t 1.27, 122 cases).
- **F4:** The market's own direction does not decide it. The fade is +1.06 % (t 1.36) after the market fell over the week and +1.79 % (t 1.68) after it rose. The calm and agitated splits are also both positive: +1.32 % (t 1.68) and +0.66 % (t 0.42).
- **F5:** The effect is spread thin, and too few cases per coin is the limit. The fade is positive on 8 of 10 coins: DOGE +4.34 % (t 2.89, 17 cases), ADA +3.44 % (20 cases), ATOM +3.54 % (16 cases), XRP +1.92 % (49 cases). It is about zero on LTC (-0.46 %, 46 cases) and XMR (+0.15 %, 52 cases). The choppy regime covers only 24 % of coin-days, so each coin contributes few independent 7-day cases.
- **F6:** The 7-day horizon is the right one. At a 7-day lookback, the fade is +0.61 % at 3 days (t 2.08), +1.42 % at 7 days (t 2.16) and +0.25 % at 14 days (t 0.18).
- **F7:** Per case the move is small against what a trade costs. The total move is +0.40 % and the unusual move +0.44 % (strength 0.037, t 1.02), against a cost of 0.34 % per trade. The book's Sharpe is 0.24, below holding by 0.25.

## Ideas
- `133-08.g1.b1_choppy-weekly-lead-more-coins` (from F1, F2, F3, F5): In a choppy market, a coin whose 7-day return has run further ahead of the average 7-day return of the other coins in its market gives that lead back against them over the next 7 days, and one that has fallen further behind them catches up. The wider the 7-day gap either way, the larger the move back.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

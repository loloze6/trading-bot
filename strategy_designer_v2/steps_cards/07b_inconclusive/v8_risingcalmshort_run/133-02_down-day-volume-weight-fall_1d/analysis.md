---
line: 7.b inconclusive
backtest: 133-02_down-day-volume-weight-fall_1d
idea tested: 133-02_down-day-volume-weight-fall
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3690 USD
---
## Findings
- **F1:** Step 5's main measure points the way the idea predicts but stays short of the bar: a |forecast|-weighted short-side 3-day excess return of +0.44 % with a t of 1.32 (504 cases, 313 days). Only 8 of the 12 brief coins ran, and BTC holds 78 of the 181 positive-skew rising-calm cases in the explore half, so the test leaned on very few coins.
- **F2:** In the explore half (w1 to w18) the effect is not there. Rising-calm cases with heavier down-day volume (skew > 0) give a short-side 3-day excess return of -0.17 % (t -0.31, 181 cases, 122 days). The same cases with skew ≤ 0 give -0.58 % (t -0.71, 153 cases). So the positive step-5 mean comes mostly from the windows hidden from this exploration.
- **F3:** The effect is not graded across skew quintiles in rising calm at 3 days. From the lightest to the heaviest down-day volume, the short-side excess returns are -0.05 %, -1.43 %, -0.45 %, -1.08 % and +1.21 % (t 1.41, 67 cases). Spearman is 0.08 (p 0.13), so only the top fifth is on the idea's side.
- **F4:** Every other horizon shows nothing either:
- **F5:** The result is uneven across coins at 3 days. ADA has +3.35 % (t 2.05, 12 cases), while BTC has -0.35 % (t -0.55, 78), XMR -0.22 % (t -0.24, 37) and XRP +0.29 % (t 0.32, 26). So a positive pooled mean can rest on one or two coins with few cases.
- **F6:** The market's drift swamps the effect. In rising calm at 3 days, the total short move for skew > 0 is -0.83 % against an excess of -0.17 %. Step 5's size gives a normal drift of -0.43 % in the short direction and a total move of +0.09 %, which is 0.3 times the 0.30 % cost of a trade. The book lost money: Sharpe -0.44, yearly return -20.4 %.

## Ideas
- `133-02.b1_down-volume-skew-more-coins` (from F1, F5): In a rising, calm market, the heavier a coin's average volume on its down days is against its average volume on its up days over the past 10 days, the more its price falls over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.b inconclusive
backtest: 133-04.b1_down-volume-share-ten-day-fall_1d
idea tested: 133-04.b1_down-volume-share-ten-day-fall
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2505 USD
---
## Findings
- **F1:** The verdict's slope is on the side the idea predicts but short of the bar (t -1.58, 160 cases on 99 days). My own measure at the plan's 10-day horizon points the same way, and the evidence grows with the number of cases. In the plan's situation the slope of excess return on the down-volume share is -0.36 (t -2.33, 56 cases), and on abs(forecast) its t is -1.92. On all rising calm bars it is t -2.06 (93 cases). On all bars it is t -2.69 at 10 days (659 cases) and t -3.08 at 5 days (1330 cases).
- **F2:** The effect is graded across the four quartiles of the down-volume share in the situation, at 10 days. The excess return falls from +11.8 % in the lowest quartile to +1.9 %, then +0.03 %, then -1.6 % in the highest (14 cases each).
- **F3:** The ranking works, but the short loses. The situation's mean excess return is +3.0 % (t 1.34), and the verdict's short-direction excess is -1.37 %. So the signal mostly separates coins that keep rallying from coins that stall, and the supporting check fails because rising calm coins with an up 10-day return rose on average.
- **F4:** Too few cases, mostly from one coin, are what leave the result unclear rather than a sign that changes. At 10 days 30 of the 56 situation cases are BTC (t -1.80) and 9 are XMR (t -0.37); every other coin has 5 or fewer. Each year with enough cases has a negative slope: 2016 t -1.04 (15 cases), 2020 t -1.88 (24), 2021 t -0.70 (10).
- **F5:** The effect sits where the idea places it, inside rising calm markets with an up 10-day return. On rising calm bars whose 10-day return is down, the 10-day slope is +0.14 (t 0.60, 37 cases).
- **F6:** Only 8 of the 12 listed coins ran, and ATOM, DOGE, TRX and ADA had 1 to 5 windows each. Coins available in the data but not tested include ETH and LTC (all four folds), and LINK, UNI, AAVE, AVAX, SOL, INJ, SUI, TAO and ONDO (folds A and D or D only). That is far more cases for an idea whose slope is on the predicted side but under-powered.

## Ideas
- `133-04.b1.b1_down-volume-share-more-coins` (from F1, F2, F4, F5, F6): In a rising, calm market, when a coin's 10-day return is still up, the larger the share of that period's volume traded on its down days, the more its price falls over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

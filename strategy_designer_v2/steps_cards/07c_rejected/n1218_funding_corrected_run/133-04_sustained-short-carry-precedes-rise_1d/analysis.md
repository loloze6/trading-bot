---
line: 7.c no effect
backtest: 133-04_sustained-short-carry-precedes-rise_1d
idea tested: 133-04_sustained-short-carry-precedes-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3824 USD
---
## Findings
- **F1:** The tested shortfall forecast points the opposite way from the idea at every horizon on the explore half: the slope of the demeaned forward return on the forecast is -0.0036 at 5 days (t -1.79, 737 grid cases), -0.0007 at 1 day (t -1.17, 3746 cases), -0.0022 at 3 days (t -1.41, 1233), -0.0029 at 10 days (t -0.73, 365) and -0.0167 at 20 days (t -1.50, 179); the step-5 verdict on all windows reads t -0.23 with an unusual move of -0.47 % per case (t -1.22).
- **F2:** The reversed effect is not caused by one coin or one period. At 5 days the slope is negative in 8 of 9 coins (ADA t -2.37, ATOM -1.90, ALGO -1.69; only XMR is flat at +0.02) and in all 4 windows (w15 -0.82, w16 -0.48, w17 -1.33, w18 -0.83), so funding above its usual level was followed by rises more than by falls.
- **F3:** The relation is not straight. At 5 days the most negative forecast quintile (funding well above usual, mean forecast -5.1) gained +3.6 % over the coin's normal drift, with 63.5 % of cases up. The middle quintiles gained +1.0 %, -1.3 % and -4.0 %. The highest-shortfall quintile (mean +6.0) gained only +0.7 %. On raw 7-day funding, the highest quintile gained +1.2 % against -0.4 % to -1.1 % for the others.
- **F4:** The continuation after above-usual funding is concentrated in calm markets. The slope on excess funding is +0.0087 (t 2.89, 157 cases, 38 days) at 5 days and +0.0061 (t 2.28, 268 cases, 64 days) at 3 days, against t 1.13 in agitated markets. It is gone by 10 days (t -0.30). In calm markets the top quartile of excess funding gained +5.0 % with 72 % up, while the other three quartiles lost about -2.6 % each. Choppy calm is the strongest at t 3.32 (70 cases, 29 days). However, 138 of the 157 calm cases fall in w18, which makes this the least sure part.
- **F5:** The continuation is not simply price momentum read through funding. Excess funding correlates +0.27 with the past 7-day return, but the past 7-day return alone predicts nothing (slope t 0.23, 675 cases). With both in one regression, the coefficient on excess funding stays at +0.0044, against +0.0036 alone.
- **F6:** In the idea's direction the move is -0.47 % per case over 5 days. That is -1.5 times the 0.32 % cost of a trade, so the book lost money (Sharpe -0.43, yearly -5.7 %). The opposite side's top quintile is about +3.6 % per case, about 11 times the cost, but it is a single quintile.

## Ideas
- `133-04.c1_funding-excess-persists-five-days` (from F1, F2, F3, F5): The further a coin's mean funding over the last 7 days rises above its usual level over the past 90 days, the more the coin's price rises over the next 5 days; the further it falls below, the more the price falls.
- `133-04.c2_calm-market-funding-excess-continues` (from F4, F5, F6): In a calm market, the further a coin's mean funding over the last 7 days rises above its usual level over the past 90 days, the more the coin's price rises over the next 3 to 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

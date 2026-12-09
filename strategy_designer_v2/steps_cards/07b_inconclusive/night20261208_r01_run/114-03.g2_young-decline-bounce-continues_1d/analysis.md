---
line: 7.b inconclusive
backtest: 114-03.g2_young-decline-bounce-continues_1d
idea tested: 114-03.g2_young-decline-bounce-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3749 USD
---
## Findings
- **F1:** Where the idea predicts, the effect sits in young falls only. On the explore half's 10-day grid of falling-regime cases, after a 10-day rise the excess 10-day return is +5.6 % (t 2.73, 49 cases) when the falling state is at most 40 days old. It turns to -3.1 % (t -1.62, 22 cases) at 41 to 70 days and to -5.5 % (t -1.59, 22 cases) at 71 to 120 days.
- **F2:** The days since the falling state began, counted from the record's `regime_trend` column, predict the excess return on their own: slope -0.00076 per day at 5 days (t -3.82, 228 cases), -0.00045 at 10 days (t -1.49) and -0.00134 at 20 days (t -2.56, 207 cases). Excess 10-day return by age of the state is +1.2 % at 40 days or less (133 cases), -1.6 % at 41 to 70 days (48) and -2.9 % at 71 to 120 days (47).
- **F3:** The tested forecast's age term does not carry that youth. The `fall_age` component (capped at 120 bars, standardised over 320 bars) has a slope on the excess return of t 0.45 at 10 days and t 0.24 at 20 days. The full forecast has t 0.12 at 10 days on the same 228 cases, so the equal-weight mix of momentum, age and offset dilutes the effect.
- **F4:** The 10-day rise alone points the idea's way, more clearly at 5 days (slope 0.103, t 2.14, 210 cases) than at 10 days (t 1.23) or 20 days (t 1.89).
- **F5:** The effect is mixed across periods and regimes. The forecast slope at 10 days is t -3.01 in 2018 (58 cases) and +2.00 in 2019 (82 cases). It is t -1.04 in agitated markets (59 cases) and t 0.00 in calm ones (136 cases). By coin the t runs from -1.12 (LTC) to +1.02 (XMR).
- **F6:** The full test's main slope is on the predicted side but short of the bar: +0.00138, t 1.27, 1059 cases over 236 days. Its size is an unusual move of +0.79 % (t 1.26), 0.037 of a usual move. The total move of +0.64 % is 2.1 times the 0.30 % cost of a trade. In the explore half only 6 of the brief's 12 coins ran, and only 228 grid cases there were falling with a nonzero forecast, while the data holds more coins (ETH, XRP, LINK, UNI, AAVE, SOL, NEAR) in the same folds.

## Ideas
- `114-03.g2.b1_young-decline-bounce-more-coins` (from F6, F4): In a falling market, the larger the coin's rise over the past 10 days and the fewer days since its falling state began, the larger its rise over the next 10 days.
- `114-03.g2.b2_young-decline-bounce-five-days` (from F1, F2, F4): In a falling market, the larger the coin's rise over the past 10 days and the fewer days since its falling state began, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.c no effect
backtest: 133-03.e3_absorbed-down-volume-shift-rise_1d
idea tested: 133-03.e3_absorbed-down-volume-shift-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4070 USD
---
## Findings
- **F1:** The tested direction is absent: in rising calm, the plan's slope of 5-day excess return on the down-volume-shift forecast is -0.00079 (day-clustered t -0.93, 616 grid cases, 271 days), and the idea's size is +0.12 % per case (t 0.18, 0.010 of the usual 11.88 % move), 0.4 times the 0.32 % cost of a trade.
- **F2:** The market leans the other way, as the brief's theory says: the level of up-day volume share over the last 20 days predicts the 10-day excess return with a slope of +0.42 (day-clustered t 1.96, 92 cases on 58 days), and its top quartile (share 0.71) has a mean excess of +10.3 % with 74 % of cases up, against -0.6 % and -1.3 % for the two lowest quartiles (shares 0.41 and 0.50).
- **F3:** At 5 days the same 20-day up-volume share is weaker: slope t 1.57 (190 cases, 120 days); its top quintile earns +5.7 % excess with 61 % up. The 10-day share is also weaker (t 1.38), and the 10-against-20 shift is weakest (t 0.97).
- **F4:** The shift's effect shows at 1 day on the up side only: the quintile with volume shifted most toward up days (change +0.29) has a next-day excess of +0.75 % (t 2.13, 200 cases, 62 % up). The quintile shifted most toward down days has +0.06 % (t 0.16), so the down-day shift the plan bought on carries nothing next day.
- **F5:** The up-volume lean overlaps the coin's own path. The 20-day share correlates 0.64 with the 20-day return, and with that return in the regression the share's t falls to 1.20 at 5 days and 1.42 at 10 days, while the return's t stays at 0.61 and 0.63. The share carries more than the price path, though not significantly.
- **F6:** The lean is uneven across coins and years at 5 days. The slope on the 20-day share is positive for XRP (t 2.48, 18 cases), ETH (t 1.76) and BTC (t 1.58), and negative for BCH (t -1.09) and ZEC (t -0.70). It is positive in 2016 (t 1.72) and 2020 (t 1.07) and negative in 2019 (t -1.71).

## Ideas
- `133-03.e3.c1_up-day-volume-share-drift` (from F2, F3, F5, F6): In a rising calm market, the larger the share of a coin's volume traded on up days over its last 20 days, the more its price rises over the next 10 days, as buyers still adding keep the trend's drift going.
- `133-03.e3.c2_up-volume-shift-next-day` (from F4, F1): In a rising calm market, the larger the shift of a coin's volume toward up days over its last 10 days, against the 20 days before, the more its price rises over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

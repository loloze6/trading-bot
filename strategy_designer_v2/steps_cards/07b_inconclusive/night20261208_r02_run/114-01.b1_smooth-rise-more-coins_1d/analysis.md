---
line: 7.b inconclusive
backtest: 114-01.b1_smooth-rise-more-coins_1d
idea tested: 114-01.b1_smooth-rise-more-coins
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3703 USD
---
## Findings
- **F1:** The tested forecast leans the predicted way but is weak and unstable across horizons in the explore half: the date-clustered slope t of excess return on the forecast is 1.30 at 7 days (1,730 cases, 335 dates), 0.82 at the plan's 14 days (816 cases, 158 dates) and 0.57 at 28 days (408 cases, 78 dates), against 1.78 in step 5 on every window. Moving the horizon would not give a clearer answer.
- **F2:** The effect lives in the rising trend regime and turns against the idea in the falling one. At 14 days the slope t is +1.26 when rising (331 cases, 108 dates), +0.43 when choppy (187 cases) and −0.79 when falling (239 cases, 69 dates). At 7 days it is +1.35 when rising and −0.38 when falling.
- **F3:** Inside the rising regime, the excess 14-day return climbs steadily with the forecast among cases with a forecast above 0: −1.7 % in the low third, +3.2 % in the middle third and +6.5 % in the high third (75, 75 and 76 cases). That is a top-minus-bottom gap of +8.2 points, larger than the +4.4 points over all regimes (high +2.6 %, low −1.8 %).
- **F4:** The year that drags the pooled slope down is the bear year: 2018 has a slope t of −4.10 (120 cases, 31 dates), while 2021 has +1.53. This is the falling-regime loss of F2 diluting the pooled test, not noise spread across years.
- **F5:** Smoothness itself carries little in these bars. Among 28-day rises, the efficiency ratio alone has a slope t of −0.62 (308 cases, 84 dates) and the raw return-times-efficiency product −0.16. In the rising regime, the efficiency-ratio thirds give +1.5 %, +10.1 % and +1.9 %, which does not rise steadily. The forecast's edge comes from the size of the rise against its own recent history more than from how smooth it was.
- **F6:** The size is on the idea's side but cannot yet be told from zero (unusual move +2.14 % per 14-day case, strength 0.082, t 1.98 over 630 days). The total move of +4.73 % is 16 times the 0.30 % cost of a trade, so cost is not what blocks the book. The test already used all 19 coins and all four folds of daily data, so no more data is available.

## Ideas
- `114-01.b1.b1_smooth-rise-in-rising-markets` (from F2, F3, F4, F6): The more a coin has risen over the past 28 days and the more smoothly it rose, its net 28-day gain being a larger share of the sum of its daily moves in either direction, the more it keeps rising over the next 14 days, only while the coin is in a rising market.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

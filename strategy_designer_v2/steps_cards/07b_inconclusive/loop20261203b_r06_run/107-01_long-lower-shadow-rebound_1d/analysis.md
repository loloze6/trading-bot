---
line: 7.b inconclusive
backtest: 107-01_long-lower-shadow-rebound_1d
idea tested: 107-01_long-lower-shadow-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3575 USD
---
## Findings
- **F1:** Step 5's main measure is on the side the idea predicts but just short of the bar: the forecast slope t is 1.99 against the 2 needed, with 1,095 grid cases on 480 days, and the top third of forecasts beats holding by +0.51 % over 3 days.
- **F2:** The evidence is thin: the regime covers only 16 % of the coins' days, and in the explore half only 312 three-day grid cases on 4 coins fall in it (LTC 155, XMR 60, ZEC 56, XRP 41), where the same slope has t 0.42; the size has t -0.60 (977 cases, 579 days), which cannot be told from 0.
- **F3:** The effect does not settle in any one part of the data, so there is no subset to narrow the idea to:
- **F4:** The longest-shadow quintile's 3-day excess return depends on which days start the grid. It is +1.67 % (t 0.76, 63 cases) on the plan's grid but -0.92 % (t -0.41) and -0.75 % (t -0.50) on the grids shifted by one and two days. So the observed gradient is noise of the grid, not a located effect.
- **F5:** Other horizons do not show the effect either:
- **F6:** Per case, the total 3-day move (+0.14 %) is half the 0.31 % cost of a trade. Even a confirmed version needs the larger samples of more coins to show whether its top cases clear that cost.

## Ideas
- `107-01.b1_lower-shadow-rebound-more-coins` (from F1, F2, F3, F4): In a rising, agitated market, the longer a day's lower shadow (the distance from the lower of its open and close down to its low) is against the coin's average daily range over the past 20 days, the larger the coin's rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

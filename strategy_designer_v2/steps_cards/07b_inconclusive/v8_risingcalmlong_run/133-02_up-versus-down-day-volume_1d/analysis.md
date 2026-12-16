---
line: 7.b inconclusive
backtest: 133-02_up-versus-down-day-volume_1d
idea tested: 133-02_up-versus-down-day-volume
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4930 USD
---
## Findings
- **F1:** The effect is on the side the idea predicts at every horizon in the explore half: the slope of excess return on the forecast has t 3.02 at 1 day (1,264 cases), 2.84 at 3 days (414), 2.68 at 5 days (246) and 2.59 at 10 days (121), while step 5's main measure on all windows stops just short at t 1.90 on 616 cases.
- **F2:** The effect is graded as the idea says. The mean 5-day excess return is -0.32 % at a zero forecast (131 cases), +0.36 % for forecasts 0 to 5 (43), +2.15 % for 5 to 10 (25), +8.61 % for 10 to 15 (18) and +6.04 % above 15 (29). On the raw up/down volume ratio, the lowest quintile averages -1.15 % and the highest +4.66 %.
- **F3:** Too few cases per coin, more than an absent effect, explains the unclear result. At 5 days ETH carries the slope (t 3.42 on 84 cases), and without ETH it falls to t 0.87 on 130 cases. At 1 day it is still t 1.89 without ETH (672 cases), with XRP at t 2.06 (92) and BTC at t 1.04 (390). Only one coin has more than 90 five-day cases, because the regime covers 12 % of the coins' days.
- **F4:** The lean adds information beyond the price's own path, which the brief requires. With the 20-day return and the 20-day share of up days in the same regression, the ratio's t stays at 2.81 at 1 day (1,048 cases) and 2.12 at 5 days (201 cases), while the two path measures have t of 0.43 and -0.12 at 1 day.
- **F5:** The idea's size is large against the cost of a trade. The unusual move is +2.70 % per case over 5 days (t 2.76 over 261 days, strength 0.224), the total move is +3.63 %, and one trade costs 0.32 %. Step 6 found the book profitable enough (Sharpe 2.14, 0.32 above holding).
- **F6:** The test used little of the available data. Only 7 coins ran: ATOM and DOGE gave 4 five-day cases each, and AVAX and INJ none in the explore half. Coins with daily data in the folds were left out: LTC, XMR, ADA, LINK, TRX, UNI, AAVE, SOL, NEAR, SUI, TAO and ONDO.

## Ideas
- `133-02.b1_up-day-volume-lean-more-coins` (from F1, F2, F3, F4, F6): In a rising calm market, the heavier a coin's average volume on its up days is than its average volume on its down days over the last 20 days, the more its price rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

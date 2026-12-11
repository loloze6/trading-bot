---
line: 7.c no effect
backtest: 127-02_heavy-volume-less-stretch-rises_1d
idea tested: 127-02_heavy-volume-less-stretch-rises
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3930 USD
---
## Findings
- **F1:** The market did the opposite of the idea. Among rising coins on heavy-volume days, the further the close sat above its 20-day mean (in 20-day swings), the larger the excess rise that followed. The slope of excess return on the stretch, with one day's cases averaged together, is positive at every horizon: 1 day t 1.20 (1264 cases, 579 days), 3 days t 2.36 (412 cases, 186 days), 5 days t 1.58 (246 cases, 119 days), 10 days t 2.83 (125 cases, 61 days). This matches the plan's proximity slope of -0.0013 with t -0.90.
- **F2:** Split at the median stretch, heavy-volume days in the stretched half beat the coin's average 5-day move by +5.37 % (t 1.91 by day, 178 cases, 89 days, 53 % positive). Unstretched heavy-volume days lagged it by -1.64 % (68 cases, 37 % positive). Over 3 days the stretched half earned +4.33 % (t 2.12, 280 cases, 134 days, 58 % positive) against -0.56 % for the unstretched half (132 cases). So the young-rise bursts the brief counted on carried no rise beyond ordinary.
- **F3:** The pattern is broad across coins but not across periods. Over 3 days the stretched heavy-volume cases beat the unstretched ones in 8 of 9 coins: ALGO +3.8 vs -3.3 %, ATOM +3.7 vs -2.0 %, BCH +5.7 vs -1.9 %, ETH +2.7 vs -0.4 %, LTC +4.4 vs +0.5 %, XMR +3.5 vs -2.6 %, ZEC +3.3 vs +0.6 %, TRX +1.7 vs -0.4 %. Removing DOGE leaves the 3-day slope at t 2.39. However, the per-window slope is positive in only 4 of 12 windows over 3 days and 4 of 10 over 5 days. The stretched 5-day gains concentrate in 2017 (+13.2 %, 32 cases) and 2021 (+7.4 %, 79 cases).
- **F4:** Big moves carry much of the short-horizon result, but not the 10-day one. Clipping excess returns at ±30 % drops the heavy-volume slope to t 1.47 over 3 days and t 0.90 over 5 days. It stays at t 2.96 over 10 days (125 cases, 61 days), and the most stretched quarter of heavy-volume days returned +13.8 % excess over 10 days (t 2.35, 63 cases).
- **F5:** Volume adds little to stretch on its own. The same stretch slope on light-volume rising days is t 2.42 over 1 day, 2.27 over 3 days and 2.05 over 5 days. The heavy-volume ratio itself barely grades the move (log volume-ratio slope t 0.23 over 3 days, 0.58 over 5 days, 1.36 over 10 days). Heavy volume matters only at 10 days, where the light-volume stretch slope is t 0.33 against heavy's 2.83.
- **F6:** Size against cost: the book's cases moved +1.78 % in total per 5-day case, 5.5 times the 0.32 % trade cost. The stretched heavy-volume cases moved about +5 % excess over 5 days, so an idea on the opposite side has room to pay.

## Ideas
- `127-02.c1_stretched-volume-burst-extends` (from F1, F2, F4, F5): In a rising market, after a day traded on heavier volume than the coin's 30-day average, the more the close is stretched above its 20-day mean, measured in its 20-day swing, the larger the rise over the next 10 days.
- `127-02.c2_stretched-burst-short-continuation` (from F1, F2, F3): In a rising market, after a day traded on heavier volume than the coin's 30-day average, the more the close is stretched above its 20-day mean, measured in its 20-day swing, the larger the rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

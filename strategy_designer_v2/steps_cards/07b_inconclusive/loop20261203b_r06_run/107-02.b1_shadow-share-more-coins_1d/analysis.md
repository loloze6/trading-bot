---
line: 7.b inconclusive
backtest: 107-02.b1_shadow-share-more-coins_1d
idea tested: 107-02.b1_shadow-share-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3540 USD
---
## Findings
- **F1:** The tested slope is on the predicted side but too weak to show. Step 5's day-clustered slope t is +1.32 over 480 days. The size of the effect points the other way: the unusual move per case is -0.49 % (t -0.95, 602 days), the total move is -0.03 % against a 0.31 % trade cost, and the top third of forecasts beats the drift by only +0.007 %.
- **F2:** The response is not graded. On the explore half at 3 days, the terciles of shadow share give mean excess returns of +0.98 % (low), -1.63 % (mid) and +1.49 % (high), with about 113 cases each. Quartiles of shadow size against the 20-day swing give +1.20 %, -1.53 %, -0.72 % and +1.68 % (76 cases each). Neither rises steadily from small to large shadows.
- **F3:** No other horizon shows the effect, and the longest goes against the brief. The shadow-share slope t is +0.08 at 1 day (644 days), +0.97 at 3 days (211 days), +0.25 at 5 days (126 days) and -0.13 at 10 days (60 days). Shadow size against the swing has t -2.41 at 10 days (54 days), so longer shadows were followed by smaller rises there.
- **F4:** The effect does not sit in one part of the data. By coin, the 3-day slope t is +1.65 on LTC (173 days), -0.43 on XMR, -1.06 on XRP and +0.18 on ZEC. By year, only 2018 reaches t +2.87, on just 26 days; 2017, 2019, 2020 and 2021 run from -0.55 to +0.76.
- **F5:** No subset of the situation turns it clear. The share slope t is +1.33 on days that closed below their open (120 days) against +0.16 on up days (114 days), and +0.72 against +0.53 when the past 5 days fell or rose. Depth of the dip against the swing (t +0.38) and close location in the range (t +0.92) are no stronger than the shadow share.

## Ideas
- No ideas: The test already used every coin and fold available on daily bars, and the effect is too small to cover costs (F1). It is ungraded (F2), absent at other horizons and reversed at 10 days (F3), and not concentrated in any coin, period or day type the data can support (F4, F5). No amended idea on the theme is worth testing.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

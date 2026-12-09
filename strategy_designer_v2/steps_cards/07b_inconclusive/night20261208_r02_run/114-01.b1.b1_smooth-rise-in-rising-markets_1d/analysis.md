---
line: 7.b inconclusive
backtest: 114-01.b1.b1_smooth-rise-in-rising-markets_1d
idea tested: 114-01.b1.b1_smooth-rise-in-rising-markets
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.2258 USD
---
## Findings
- **F1:** On the explore half, the forecast's slope on the next 14-day excess return in the rising regime is on the predicted side but under the bar (slope +0.0051, t 1.30, 320 grid cases on 108 days), and it keeps that side at 7 days (t 1.06, 685 cases) and 28 days (t 1.00, 160 cases), matching step 5's full-data t of 1.66 on 450 cases.
- **F2:** The effect is too spread out for this sample to show clearly: every coin's slope is under 1.1 in t, 7 of the 8 measurable coins are positive (only XRP is negative, t -0.96), and the years swing from -2.96 (2018, 8 days) to +1.32 (2021).
- **F3:** Cases with a positive forecast end +3.5 % above the coin's normal 14-day drift against -4.8 % for the zero-forecast cases (220 against 100 cases), so the rising-market lean has the predicted sign.
- **F4:** The grading is blunt because the forecast saturates: the top quartile of positive forecasts sits at a mean of 19.98, near the cap of 20, and earns +0.2 % (t 0.06), while the third quartile (mean 12.0) earns +12.6 % (t 1.57).
- **F5:** Among rising 28-day paths, smoothness adds nothing visible: the slope of the excess return on the efficiency ratio is +0.022 with t 0.14 (162 cases, 63 days), and the large-but-jumpy rises (+21.5 %, 12 cases) do better than the large-and-smooth ones (+5.0 %, 69 cases).
- **F6:** The slope is strongest where the agitation has not settled (unknown: t 1.64, 107 cases) and is near zero in both the calm (t -0.16) and agitated (t 0.22) states, so no single agitation regime holds the effect.
- **F7:** The backtest ran on only 12 coins, several of them on one to six windows (AAVE, FIL and GRT on 1 window, CRV on 2), while the data also holds ETH, ADA, LINK, UNI, SOL, AVAX, INJ, NEAR, SUI, TAO and ONDO on daily bars, which would add rising-regime cases.

## Ideas
- `114-01.b1.b1.b1_smooth-rise-more-coins` (from F1, F2, F3, F7): The more a coin has risen over the past 28 days and the more smoothly it rose, its net 28-day gain being a larger share of the sum of its daily moves in either direction, the more it keeps rising over the next 14 days, only while the coin is in a rising market.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

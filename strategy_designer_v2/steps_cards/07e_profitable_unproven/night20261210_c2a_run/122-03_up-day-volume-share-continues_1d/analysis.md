---
line: 7.e profitable but not proven
backtest: 122-03_up-day-volume-share-continues_1d
idea tested: 122-03_up-day-volume-share-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4574 USD
---
## Findings
- **F1:** Most of the book's gain is the market's own rise, not timing: on the rising days, 13.55 of its 20.42 bps a day come from the position times the coin's mean daily return, and the remaining 6.87 bps of timing has t 1.27 over 1371 days.
- **F2:** The forecast adds little to a plain volatility-targeted long held in the rising regime: the book's Sharpe is 1.95, the same sizing with the forecast removed reaches 1.88, and holding the coins reaches 1.75.
- **F3:** The gain is concentrated in one window and a few days: w16 alone gives 63 % of the book's gain (the coins held there rose 190 bps a day), w13, w17 and w18 lose, and the best 30 of 1371 days give 76 % of the gain.
- **F4:** Three coins carry the book: ETH gives 37 % of the gain, DOGE 17 % (DOGE's held days rose 279 bps a day) and LTC 17 %, while ZEC gives 0.2 %.
- **F5:** Inside the rising regime the tested up-day volume share barely predicts the move at any horizon, with slope t of 1.27 at 1 day (4359 cases), 1.34 at 3 days (1440), 1.10 at 5 days (848), 0.86 at 10 days and -0.53 at 20 days, so the idea is not real where the book earns.
- **F6:** In choppy markets the same up-day volume share predicts the opposite, a weaker move: its slope is negative at 1 day with t -3.60 (2551 cases) and at 3 days with t -2.31 (836 cases), in both choppy agitated (t -2.58) and choppy with unsettled agitation (t -2.32).
- **F7:** The choppy fade is broad: the 1-day slope is negative on all 10 coins measured (BCH t -2.01, ALGO t -1.84) and in every year from 2016 to 2021 (t from -0.50 to -2.56).
- **F8:** Over 3 days in choppy markets, the low third of up-day share has a mean excess return of +0.45 % against -1.24 % for the middle third and -0.87 % for the high third (about 279 cases each).
- **F9:** In choppy agitated markets, a high 10-day volume against its 60-day average is followed by a rise: per standard deviation the slope is +1.10 % at 1 day (t 3.20, 398 cases) and +3.12 % at 3 days (t 3.29, 131 cases).
- **F10:** In rising calm markets, a high 10-day volume against its 60-day average predicts a rise, with t 2.61 at 1 day (631 cases), 2.75 at 3 days (203 cases) and 2.46 at 5 days (117 cases). Most of this comes from ETH (t 3.40 over 85 cases) and from 2019 (t 2.68), and it turns negative in 2020 (t -1.27).

## Ideas
- `122-03.e3_calm-uptrend-volume-surge-continues` (from F10, F5): In a rising, calm market, the higher a coin's volume over the last 10 days against its own 60-day average, the larger its rise over the next 3 days.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `122-03.e1_choppy-up-volume-share-fades` (from F6, F7, F8): In a choppy market, the larger the share of a coin's volume over the last 10 days that traded on its up days, the larger its fall over the next 3 days.
- `122-03.e2_choppy-agitated-volume-surge-rises` (from F9): In a choppy, agitated market, the higher a coin's volume over the last 10 days against its own 60-day average, the larger its rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

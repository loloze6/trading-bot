---
line: 7.a not observable
backtest: 110-03_steady-climb-peak-breakout_1d
idea tested: 110-03_steady-climb-peak-breakout
step 5: not observable
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4924 USD
---
## Findings
- **F1:** The test got 22 cases on 22 distinct days, against the plan's minimum of 30. On the explore half (w1 to w18) the record holds only 11 forecast rises. All 11 are in rising calm: BTC 5, ETH 5, XRP 1, and BCH, LTC and ZEC 0. That is 1,170 rising-calm coin-days for 11 cases, one case per about 106 rising-calm days.
- **F2:** Only 6 of the brief's 12 coins ran (BTC, ETH, LTC, XRP, ZEC, BCH), and BCH and XRP ran in only 7 of the 18 windows. ALGO, CRV, FIL, DOGE, LDO and GRT have no record at all, so the coin count halved the possible cases.
- **F3:** The situation itself is rare. Rising calm covers 11 % of coin-days overall and is almost absent on some coins: LTC 2.7 %, BCH 3.6 %, ZEC 9.2 %, against BTC 21 % and ETH 26 %. It is 0 % to 0.5 % in windows w5, w8, w9, w12, w16 and w17. Of the 45 first-in-20-days 60-day closing-high breaks recomputed in the windows, only 10 fell in rising calm.
- **F4:** The windows are short against the idea's times, so cases are lost at both ends. The windows average 122 bars, against the plan's 60-day high plus 20-day no-prior-break lookback (80 bars) and its 20-bar horizon. 8 of the 11 forecast rises fall in a window's first 80 bars, and 1 of 11 falls in the last 20 bars, where its outcome runs past the window.
- **F5:** The outcome varies widely from case to case, so the plan's 30-case floor is needed. The recomputed rising-calm breaks had a 20-day forward return of mean +27.8 % with a standard deviation of 38.3 % (9 cases). The record's cases had a mean of +34.3 % with a standard deviation of 31.2 % (10 cases with an outcome inside the window). Yet the measured size, +13.6 % unusual move with t 2.42 over 22 days (0.61 of a usual move), points the idea's way.
- **F6:** At one case per about 106 rising-calm coin-days (F1), 30 cases need about 3,200 rising-calm coin-days, roughly three times what these 6 coins give. Running all 19 coins with data adds DOGE, ADA, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO and XMR. Those coins hold fold A and D bull-market stretches of high rising-calm share, so all 19 together should reach the minimum on daily bars.

## Ideas
- `110-03.a1_steady-breakout-all-coins` (from F1, F2, F3, F6): In a rising, calm market, when a coin closes above an earlier peak that had stood for weeks, it rises over the next 20 days. The smaller the coin's daily swings over the 20 days of its climb to that close, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

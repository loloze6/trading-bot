---
line: 7.b inconclusive
backtest: 134-01.g1.b1.b2_falling-calm-failed-rebound-slide_1d
idea tested: 134-01.g1.b1.b2_falling-calm-failed-rebound-slide
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2402 USD
---
## Findings
- **F1:** The test's result lies on the side the idea predicts but just short of the bar. The mean short-signed unusual 20-day move is +6.34 % per case (0.268 of a usual 20-day move), with a day-grouped t of 1.9996 on 73 cases over 43 days, and the Spearman check passed at 0.104.
- **F2:** Over the explored windows (w1 to w18), in falling calm, a sharp fall that kept sliding over the next two days is followed by a large unusual fall. Short-signed it is +22.2 % over 20 days (t 3.21, 12 cases, 8 days), +13.5 % over 10 days (t 3.22) and +12.2 % over 5 days (t 4.62). A sharp fall that rebounded is followed by -0.7 % over 20 days (t -0.21, 10 cases), which is nothing.
- **F3:** The effect grows with how little the coin recovered, though most of the step is between net slides and net rebounds. Across recovery quartiles (mean recovery -1.35, -0.58, +0.49 and +1.77 usual daily moves), the short-signed 20-day unusual move is +21.4 %, +25.6 %, +4.4 % and -3.1 % (5 to 6 cases each).
- **F4:** The effect is not unique to falling calm. Failed rebounds in calm markets of any trend give +17.1 % over 20 days (t 3.53, 19 cases, 14 days). In rising calm it is +7.9 % (4 cases) and in choppy calm +8.6 % (3 cases).
- **F5:** The explored cases are thin and concentrated, which is why the full test's t stays near 2. The falling-calm slides come from 2018 (9 cases, +23.1 %) and 2019 (3 cases, +19.6 %) only. By coin they come from LTC (5 cases, +27.1 %, t 4.36) and XMR (6 cases, +18.0 %, t 1.72).
- **F6:** Only 7 coins ran in the record (LTC, XMR, XRP, ADA, DOGE, TRX, ALGO); CRV, GRT and FIL have no data. Twelve other coins with daily data are unused in all four folds: BTC, ETH, ZEC, LINK, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI and TAO/ONDO. More data would add falling-calm cases to a result that is already on the predicted side.

## Ideas
- `134-01.g1.b1.b2.b1_failed-rebound-slide-more-coins` (from F1, F2, F3, F5, F6): In a falling, calm market, after a one-day fall that is sharp against the coin's usual daily move, the less the coin has recovered two days later (its close then against the fall day's close, in usual daily moves, from a strong rebound down to a further slide), the larger its fall over the next twenty days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

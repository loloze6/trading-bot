---
line: 7.b inconclusive
backtest: 106-01.b2.d2_capitulation-down-day-rebound_1d
idea tested: 106-01.b2.d2_capitulation-down-day-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2448 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but falls short of the bar. The slope t is +1.28 on 141 grid cases over 106 days, and the forecast-weighted mean excess return is +2.29 %. The unusual move is +0.49 % per case with t 0.71 over 213 days, a strength of 0.060 of a usual 3-day move (8.56 %). That is the size real ideas usually have, measured on too few independent cases to be told from 0.
- **F2:** In the explore half, only 5 of the 12 listed coins ever traded: ETH (11 windows), LTC (16), XMR (7), XRP (6) and ZEC (7). The rebuilt 3-day grid leaves only 33 cases in choppy agitated after a 5-day fall, so each subgroup has 2 to 12 cases. The case count, not the sign, is what holds the result back.
- **F3:** Most of the evidence is positive but not graded cleanly. The mean excess return on the 3-day grid is +3.17 % (t 1.41, 33 cases). By size of the day's fall, the quartiles' excess returns are +1.61 %, +5.00 %, +0.80 % and +3.69 %. By coin, 4 of 5 are positive (XMR +9.09 %, ZEC +3.20 %, LTC +2.70 %, ETH +4.69 %; XRP −1.82 %). By year, 3 of 4 are positive (2020 +3.44 %, 2021 +3.59 %).
- **F4:** The slope keeps the predicted sign at every horizon tested: t is +2.15 at 1 day (114 cases), +0.35 at 2 days, +0.88 at 3 days, +0.78 at 5 days, +0.39 at 7 days and +3.72 at 10 days (10 cases). No other horizon stands out clearly enough to move the idea to it.
- **F5:** Over all down days in the regime, the brief's own range-floor reading also points the same way. Its slope t is +2.24 at 3 days (80 cases). At 5 days, down days in the lowest quarter of the 10-day range are followed by +3.87 % excess, against −5.90 % for the highest quarter (16–17 cases each). This supports the theme, though on equally few cases.
- **F6:** Coins in the data that the test did not use could add cases: BTC, ADA, LINK, UNI, AVAX, SOL, NEAR, SUI, TAO and ONDO. ALGO, GRT and ATOM, which the plan listed, are not in the data at all. The regime's days are only 8 % of the coins' days, so widening the coins is the only way to more cases.

## Ideas
- `106-01.b2.d2.b1_capitulation-rebound-more-coins` (from F1, F2, F3, F6): In a choppy, agitated market, on a down day that ends a fall over the previous 5 days, the larger the day's fall, the larger the rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

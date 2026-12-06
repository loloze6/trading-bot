---
line: 7.a not observable
backtest: 063-01.d2.e1.e1.e1.e2.e1_calm-rise-exceptional-burst-continues_1d
idea tested: 063-01.d2.e1.e1.e1.e2.e1_calm-rise-exceptional-burst-continues
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.3533 USD
---
## Findings
- **F1:** The idea's situation produces few independent cases. In the explore half, 16.9 % of all bars are rising calm. Within those 967 rising-calm bars the forecast is positive on only 28.5 % (median forecast 0, 75th percentile 1.4). The 10-day grid then keeps one bar in ten. The result is 25 grid cases from 5,726 bars, about 1 case per 230 coin-days. The full test reached 66 against the plan's minimum of 100.
- **F2:** The cases are concentrated in a few periods. 17 of the 25 cases fall in 2020, and 17 come from just two windows (w14: 8, w15: 9). Seven of the sixteen windows have no rising-calm bars at all (w5, w6, w7, w9, w12, plus 2 and 4 bars in w16 and w17). 2017 and 2018 give 1 case and 0 cases. Too few years in the regime is one cause.
- **F3:** Too few coins is the other cause. Only 5 of the plan's 12 coins ran in the explore half. BTC alone gives 14 of the 25 cases; ETH, XMR, XRP and ZEC give 4, 3, 2 and 2. Four of the plan's coins (DOT, GRT, ATOM, ALGO) are not in the available data at all. AAVE, DOGE and TRX exist only in folds A and D and in a few windows of B and C.
- **F4:** The outcome varies a lot from case to case, so many cases are needed. The excess 10-day return has a standard deviation of 23.9 % against a mean of +4.3 % (t 0.90 on 25 cases). Its correlation with the forecast is +0.23. Over the full data, step 5 measured +3.12 % per case (t 1.75 over 126 days). That is a positive size which cannot yet be told from 0.
- **F5:** Another bar size would not add cases. Cases are read once per 10-day grid cell, so on 12h or 4h bars the same coin-days give the same number of independent cases. Only more coin-years can raise the count. At about 1 case per 230 coin-days, the plan's 100 cases need roughly 23,000 rising-calm-eligible coin-days, about 63 coin-years. That is more than the current coins give but within reach of all 19 available coins over folds A to D.

## Ideas
- `063-01.d2.e1.e1.e1.e2.e1.a1_calm-burst-all-coins` (from F1, F2, F3, F4, F5): In a rising, calm market, the further a coin's 5-day rise, measured in its usual 5-day swings, stands above the size of its usual 5-day rises, the larger its rise over the next 10 days beyond its normal drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

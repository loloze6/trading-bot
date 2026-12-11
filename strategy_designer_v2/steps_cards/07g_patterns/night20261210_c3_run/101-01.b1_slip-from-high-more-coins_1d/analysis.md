---
line: 7.g patterns
backtest: 101-01.b1_slip-from-high-more-coins_1d
idea tested: 101-01.b1_slip-from-high-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4284 USD
---
## Findings
- **F1:** In rising calm bars of the explore half, the tested slip measure (the close against its 20-day highest close, in 30-day usual daily moves) does grade the next weeks the way the brief says, at every horizon I read. Over 10 days the deepest third of slips was followed by a -5.11 % excess return, against +7.18 % for the third nearest the high (Spearman 0.305, p 0.0009, 115 non-overlapping cases, Welch t 3.11). Over 20 days the same thirds gave -10.70 % against +12.15 % (Spearman 0.388, p 0.0031, 56 cases). Over 5 days they gave -2.43 % against +3.93 % (Spearman 0.186, p 0.0044, 233 cases).
- **F2:** The slip was the strongest of 11 bar features tested over 3 horizons (33 tests). Its 10-day p of 0.0009 is the only one under the Bonferroni bar of 0.0015. The 20-day and 5-day readings point the same way. The next strongest feature, the rise from the 20-day low, reached only p 0.06 to 0.09.
- **F3:** The book lost because it is short on nearly every bar of the regime. It held a position on 96 % of the regime's days, but the shallow-slip third rose strongly (+7.18 % excess over 10 days, +12.15 % over 20). The rising calm coins also rose overall: +3.88 % total over 10 days and +8.50 % over 20 (141 and 70 cases).
- **F4:** The book's losses come mostly from BTC and ETH. In rising calm they lost -59.9 and -99.3 bps a day, held mean positions of -1.47 and -0.88, and the coins themselves rose +37.5 and +79.9 bps a day on 459 and 435 coin-days. The coins that drifted down in the regime earned for the book: ADA +25.9 bps (coin -57.4), DOGE +44.2 bps (coin -144.3) and TRX +17.7 bps (coin -10.5).
- **F5:** Other angles showed nothing a short can use.

## Ideas
- `101-01.b1.g1_deep-slip-ten-day-fall` (from F1, F2, F3): In a rising, calm market, the further a coin's close has slipped below its highest close of the past 20 days, measured in its 30-day usual daily moves, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

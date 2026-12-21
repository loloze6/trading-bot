---
line: 7.b inconclusive
backtest: 134-01.g1.g1.g1.b1.b1.d1.d1.d2_unrecovered-fall-after-mild-slide_1d
idea tested: 134-01.g1.g1.g1.b1.b1.d1.d1.d2_unrecovered-fall-after-mild-slide
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3845 USD
---
## Findings
- **F1:** The supporting check could not run, because the forecast is saturated. In the explore half all 17 cases sit at |forecast| 20 (one unique value, standard deviation 0), and 14 of the 15 unrecovered sharp falls do too. A split at the median therefore leaves the "larger half" empty (step 5's value: None), so the inconclusive result comes from how the forecast was measured, not from a failed grading.
- **F2:** The main measure is on the side the idea predicts and above its bar: +4.14 % unusual 10-day move per case, t 2.23, 93 cases on 50 days. In the explore half the 17 cases average +11.1 %, with 88 % of them positive and a median of +9.3 %.
- **F3:** Before the forecast is capped, the grading the idea claims is there. Among unrecovered sharp falls in falling calm:
- **F4:** The situation separates cleanly. Sharp falls in falling calm still unrecovered two days later are followed by +11.0 % short-direction unusual moves (t 2.68, 15 cases, 11 days). Those that rebounded are followed by -0.2 % (t -0.11, 14 cases).
- **F5:** The evidence sits on few coins and years. LTC and XMR hold 14 of the 17 explore cases and 2018 holds 12 of them. The top 5 cases carry 65 % of the summed move. The tested coins give few falling-calm cases, and coins available in the data but not used (BTC, ETH, ZEC, LINK, SOL and others) would add cases.

## Ideas
- `134-01.g1.g1.g1.b1.b1.d1.d1.d2.b1_unrecovered-fall-more-coins` (from F1, F2, F3, F5): In a falling calm market, after a one-day fall that is sharp against the coin's usual daily move and that the coin has not recovered two days later, the further the coin's close two days after the fall sits below the fall day's own close (in usual daily moves), and the smaller the coin's fall over the three weeks before the fall day, the larger the coin's fall over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

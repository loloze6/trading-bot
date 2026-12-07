---
line: 7.b inconclusive
backtest: 103-02.d1.b1.e1_agitated-uptrend-strong-close-continues_1d
idea tested: 103-02.d1.b1.e1_agitated-uptrend-strong-close-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5324 USD
---
## Findings
- **F1:** Step 5's main measure is on the idea's side but short of the bar: a slope of 0.000894 of excess 3-day return per forecast point, day-clustered t 1.61, with 684 grid bars with a forecast above 0 on 359 days. The test is about evidence, not a lack of cases in the setup.
- **F2:** The effect is too small for this data to show clearly. Per case the unusual move is -0.08 % (t -0.18, 598 days), -0.002 of the coin's usual 8.79 % 3-day move. The total move, +0.31 %, is only 0.9 times the 0.33 % cost of a trade.
- **F3:** On the explore half the up-day effect is weak and not graded at 3 days. The slope of excess return on the positive scaled gain has a day-clustered t of 0.57 (497 cases). Up-day quartiles return +1.33 %, +0.03 %, +0.48 % and +2.30 %, so only the top quarter (scaled gain above 1.05) stands out.
- **F4:** The up-day slope is strongest at 2 days rather than 3: day-clustered t 1.92 on 752 cases. At 1, 5, 7 and 10 days its t is 0.71, -0.29, 0.93 and 0.30, so the measured horizon sits next to where the effect peaks.
- **F5:** Large down days also rebounded, on a thin base.
- **F6:** The record holds only 6 of the 12 planned coins (BTC 196 cases, ETH 129, ATOM 68, ZEC 52, BCH 33, DOGE 19). More coins with rising-agitated days are in the data: LTC, XMR, XRP, ADA, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO and ONDO. They would add independent cases to a measure whose t sits at 1.61.

## Ideas
- `103-02.d1.b1.e1.b1_strong-close-continues-more-coins` (from F1, F2, F6): In a rising, agitated market, the larger a day's close-to-close gain against the standard deviation of the coin's daily returns over the past 20 days, the larger the coin's rise over the next 3 days. A wide day that closes up carries on, by more the stronger its close.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.b inconclusive
backtest: 097-02_drop-from-recent-peak-extends_1d
idea tested: 097-02_drop-from-recent-peak-extends
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2385 USD
---
## Findings
- **F1:** Step 5's main measure is on the side the idea predicts but short of the bar. Its mean is +0.0276 with t 1.61, on 255 grid cases over 121 days. Its size is an unusual move of +1.53 % per case over 10 days (strength 0.094, t only 1.26 over 250 days), so the effect cannot yet be told from zero.
- **F2:** In the explore half (w1 to w18), on the 10-day grid in rising agitated bars with a drop below the 5-day closing high, the short's excess move is −0.26 % with t −0.10 (79 cases, 48 days). It stays near zero at every horizon tried: 3 days −0.19 % (t −0.23, 280 cases), 5 days +0.27 % (t 0.23, 161 cases) and 15 days −1.38 % (t −0.27, 51 cases). The positive t of F1 therefore comes mostly from the windows not shown here, and the effect is weak and uneven over time.
- **F3:** The effect is not graded by the depth of the drop.
- **F4:** The effect is mixed across coins and years. At 10 days the short's excess move is positive on XRP (+12.7 %, 9 cases) and ZEC (+2.6 %, 10 cases) but negative on BTC (−2.7 %, 31 cases) and ETH (−4.5 %, 16 cases). It is positive in 2019 and 2020 (+4.7 %, +4.1 %) and negative in 2017 and 2021 (−5.2 %, −2.2 %). No single part of the data carries it clearly.
- **F5:** The coin's own rise drowns the move.
- **F6:** The test used only 6 of the 12 brief coins that ran in the regime (ADA, BTC, ETH, XMR, XRP, ZEC). Rising agitated days are 16 % of the coins' days. The data available holds 13 further coins with daily bars in folds A and D (LTC in all folds; DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO), so more cases of the same situation exist.

## Ideas
- `097-02.b1_peak-drop-extends-more-coins` (from F1, F6): In a rising, agitated market, the further a coin's close has dropped below its highest close of the past 5 days, measured against its average daily range over the past 20 days, the further the coin falls over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

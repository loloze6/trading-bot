---
line: 7.c no effect
backtest: 102-02_pullback-share-toward-mean_1d
idea tested: 102-02_pullback-share-toward-mean
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3890 USD
---
## Findings
- **F1:** Inside rising agitated markets, a deeper pullback toward the 200-day mean was followed by a weaker rise, not a stronger one. On 212 non-overlapping grid cases from the explore half, the slope of the coin-demeaned return on the forecast (the share of the gap given back, standardised) was negative at every horizon from 3 to 15 days: t -1.09 at 3 days, -1.73 at 5, -1.74 at 10 and -1.31 at 15. The full test agrees: slope t -1.59 on 654 cases, top third minus bottom third -0.46 %.
- **F2:** The rise in this regime came from coins at or near their 20-day high. The 39 cases nearest the high (drawdown from the 20-day high of about 0.8 %) beat the coin's average by +5.35 % over 5 days, +8.14 % over 10 and +9.35 % over 15. The four deeper quintiles (5.8 % to 28 % below the high) beat it by only -1.89 % to -0.07 % over 5 days.
- **F3:** The 29 cases with a zero forecast (a close at its 20-day high, so no pullback) beat the coin's average by +5.67 % over 5 days and +10.46 % over 10. The 183 cases with a pullback beat it by +0.01 % and -0.92 %.
- **F4:** Among the cases with a pullback, the deepest third (mean forecast 16.0) trailed the coin's average by -2.91 % over 5 days and -3.98 % over 10. The shallowest third (forecast 1.7) beat it by +1.50 % over 5 days.
- **F5:** The pullback measured in the coin's own swings points the same way. The slope of the coin-demeaned return on the drawdown from the 20-day high, divided by the 20-day swing (less negative means a shallower pullback), was positive: t +1.44 at 5 days, +1.55 at 10 and +1.61 at 15, on 167 to 184 cases.
- **F6:** Three of the four coins with cases in the regime show the reverse of the idea. The correlation between the forecast and the 5-day coin-demeaned return was -0.24 for XMR (36 cases), -0.30 for XRP (25) and -0.21 for ZEC (32), and -0.01 for LTC (91). By year it was -0.24 in 2021 (90 cases), -0.32 in 2019 and -0.09 in 2020.
- **F7:** The size cannot pay for the tested idea. Its unusual move was +0.05 % per case over 5 days (t 0.06, 306 days, strength 0.003), against a trade cost of 0.31 %. The book's Sharpe was -0.28, against a Sharpe 0.71 higher for holding the coins.

## Ideas
- `102-02.c1_near-high-strength-keeps-rising` (from F1, F2, F3, F4, F6): In a rising, agitated market, the smaller the share of the gap between a coin's 20-day high and its 200-day mean that its close has given back, the larger its rise over the next 10 days.
- `102-02.c2_shallow-swing-scaled-pullback-continues` (from F2, F5, F7): In a rising, agitated market, the shallower a coin's pullback from its 20-day high, measured in its own 20-day swings, the larger its rise over the next 15 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

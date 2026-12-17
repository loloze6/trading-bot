---
line: 7.g patterns
backtest: 133-03.b1.b2.b1.b1_broken-low-more-coins_1d
idea tested: 133-03.b1.b2.b1.b1_broken-low-more-coins
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4454 USD
---
## Findings
- **F1:** In a calm market that is not rising (choppy calm or falling calm), the coins' 10-day return on the non-overlapping grid sits 3.84 % under the 10-day drift (t -2.50, cases of one day together; 232 cases on 110 days), while every other coin-period sits +1.12 % above it (t 0.67, 794 cases); the coins' 10-day drift is +4.37 % and their usual 10-day move is 27.3 %.
- **F2:** The tested short's own cases are calm-market cases: inside the touch regime, falling calm gives -5.20 % excess (33 cases, t -1.86), choppy calm -5.94 % (11, t -1.79) and rising calm -10.0 % (4, t -4.29); the 9 agitated cases are all positive (+4.0 %, +13.1 %, +9.1 %). The touch regime as a whole gives -2.96 % (74 cases, t -1.58) against +0.23 % outside it (t 0.25).
- **F3:** Inside the touch regime the most negative forecast quartile (mean forecast -15.1) is followed by -7.15 % excess (19 cases, t -2.88). The other three quartiles give -2.31 %, +0.90 % and -3.05 %, all with |t| < 1, so the grading is real only at the strong end.
- **F4:** In choppy calm, the weaker the coin's past 20 days, the further it falls next. By tercile of the 20-day return (-15.2 %, +3.3 %, +30.8 %) the 10-day excess runs -6.98 % (t -1.99, 17 days), -4.30 % (t -1.55) and -0.60 % (t -0.18). By the 10-day move scaled by volatility it runs -5.15 %, -5.75 % and -1.03 %. Choppy calm overall is -3.98 % (89 cases, t -2.98).
- **F5:** In falling calm, the higher the close sits above its 90-day low (terciles +7.0 %, +13.5 %, +29.5 %), the larger the further fall: -3.19 % (t -0.66), -8.26 % (t -2.26) and -8.94 % (t -2.68, 20 days). This falling calm short cell already holds 8 proven strategies, so it is not a discovery.
- **F6:** The book earns nothing because its shorts are opened across regimes and closed early. Its 299 trades lose 2.59 % gross on average and win 32 %. Trades in the shortest three duration quartiles (2.1, 8.8 and 13.5 days) lose 4.20 %, 5.53 % and 1.91 %, while the longest quartile (25.7 days) gains 1.29 %. Days held short in choppy calm earn +0.12 % a day (245 coin-days, mean allocation -0.74), but days in agitated or unknown regimes lose (falling unknown -0.11 %, unknown -0.19 %).
- **F7:** The size problem is the drift. The tested idea's total move per case, +0.32 %, is 1.0 times the 0.33 % cost of a trade, because its cases fight a +4.4 % 10-day drift. In calm non-rising markets the unusual fall (-3.8 % to -6 % per 10 days, F1 and F2) is 12 to 18 times the cost and about as large as the drift, so a short there can clear costs on the total move.

## Ideas
- `133-03.b1.b2.b1.b1.g1_calm-broken-low-fade` (from F2, F3, F7): In a calm market, when a coin closes below a low it had bounced from several times over the past 90 days, it keeps falling over the next 10 days, and the higher its close still sits above its lowest low of the past 20 days, the larger the further fall.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-03.b1.b2.b1.b1.g2_choppy-calm-slide-continues` (from F1, F4, F6, F7): In a choppy, calm market, the more a coin has fallen over the past 20 days, the more it falls over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

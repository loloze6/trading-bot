---
line: 7.b inconclusive
backtest: 133-05.g3.d3.b1_outsized-rise-uptrend-more-coins_1d
idea tested: 133-05.g3.d3.b1_outsized-rise-uptrend-more-coins
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3792 USD
---
## Findings
- **F1:** The tested result points the way the idea predicts but stops short of the bar. The forecast-weighted mean excess 5-day return is +1.63 % with a day-clustered t of 1.82, over 1516 cases on 455 days. The size is small: an unusual move of +0.51 % per case (t 1.29, 1331 days), 0.036 of a usual move and only 1.6 times the 0.32 % cost of a trade. The test already used every coin and fold the data offers, so more data is not the fix.
- **F2:** The effect sits almost entirely in agitated markets. On the 5-day grid, cases in an agitated regime gain a mean excess of +5.66 % (day-clustered t 1.90, 163 cases on 91 days, strength 0.29). Calm cases gain +0.19 % (t 0.15, 128 cases, strength 0.04) and cases of unknown agitation +0.33 % (t 0.23, 219 cases).
- **F3:** Agitated cases lead at every horizon. At 3 days they gain +2.05 % (t 1.47, 297 cases) against −0.63 % in calm; at 10 days +4.54 % (83 cases) against −0.69 % in calm. The ordering by agitation holds across horizons and is not a feature of the 5-day choice.
- **F4:** The agitated reading is not yet robust. Only 6 of 11 explored windows (54.5 %) have a positive agitated mean. DOGE carries +61 % over just 6 cases, and w16 carries +15.6 % over 37 cases. Inside agitated, the thirds by forecast are U-shaped rather than graded: low +8.4 %, mid +0.2 %, high +8.4 %.
- **F5:** Outside agitated markets the gain comes only from the largest rises. In non-agitated cases the top third by forecast earns +3.88 % (t 2.02, 116 cases) and the bottom third −2.48 % (t −1.99, 116 cases). Over all cases the top third earns +4.82 % against +1.04 % for the low third and +0.18 % for the mid third. The plan's linear weighting therefore spends most of its cases on rises that earn nothing.
- **F6:** The effect does not come from one coin. Seven of 9 coins show a positive mean excess 5-day return, with ZEC at +3.27 % (t 1.73), LTC at +2.66 % (t 1.64) and XMR at +1.39 % (t 1.11). ATOM is the exception at −1.81 % (t −0.95).

## Ideas
- `133-05.g3.d3.b1.b1_outsized-rise-uptrend-agitated` (from F2, F3, F4, F1): In an agitated market, the larger a coin's last daily rise compared with its daily moves over the last 20 days, while its 20-day return is positive, the more the coin's price rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

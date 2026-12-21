---
line: 7.c no effect
backtest: 133-02.c1.g1_choppy-broad-rise-gives-back_1d
idea tested: 133-02.c1.g1_choppy-broad-rise-gives-back
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4630 USD
---
## Findings
- **F1:** The tested idea reads zero only because the plan's cases mix modest and near-total broad rises. On the 5-day grid in choppy bars where the coin rose over 3 days, the short-signed 5-day excess return is +5.16 % (t 2.23, 70 cases on 32 days) when more than 90 % of the other coins also rose. It is +2.00 % (t 0.60, 15 cases) at 75–90 %, −0.63 % (t −0.28, 22 cases) at 50–75 %, and +0.33 % (t 0.15, 39 cases) when half or fewer rose.
- **F2:** Within choppy broad rises (share above one half), the short's 5-day excess return rises with the share of other coins up. The slope is +0.18 per unit of share (t 2.36, 107 cases). At 10 days the slope is +0.11 (t 0.91, 44 cases), while the over-90 % bucket still gives +4.95 % (t 2.16, 25 cases on 13 days).
- **F3:** The book's own short bars point the same way. The most-short tercile of its forecast (mean share up 1.00) is followed by a +8.11 % short excess over 5 days (t 2.60, 37 cases). The middle tercile (share 0.99) gives +3.02 % (t 1.12), and the least-short tercile (share 0.76) gives −1.02 % (t −0.65). The forecast and the share correlate at −0.92 on 119 bars.
- **F4:** The give-back lives in the choppy trend and nowhere else. On the 5-day grid, coin-up broad-rise cases (share above 0.5) give short excess returns of +3.47 % (t 1.68, 41) in choppy calm and +2.18 % (t 1.29, 37) in choppy agitated. Elsewhere they give +0.66 % (t 0.56, 68) in falling calm, −1.63 % (t −0.75) in falling agitated and −8.76 % (t −1.29, 68) in rising agitated. Over all regimes, a coin up with more than 75 % of others up continues by +0.44 % (t 0.23, 347 cases).
- **F5:** In choppy bars with more than 75 % of others up, the give-back does not come from the coin's own lead. Coins with the smaller 3-day rise give back +6.37 % over 5 days (t 2.74, 43 cases) against +2.80 % (t 1.23, 42) for the larger rise. Coins that lagged the others' mean give back +5.29 % (t 2.46, 52) against +3.51 % (t 1.51, 33) for coins that led. At 10 days the small rise gives +9.11 % (t 3.19, 17) against +1.66 % (t 0.56, 19). The gap between the halves is not significant.
- **F6:** The choppy broad-rise give-back is not steady across windows. On the 5-day grid it is positive in w10 (+6.64 %, t 4.56, 6 cases), w15 (+5.79 %, t 3.19, 12), w17 (+1.15 %, t 0.46, 29) and w18 (+8.48 %, t 2.11, 33), and negative in w13 (−1.92 %, t −0.68, 16).
- **F7:** The share of other coins up is often read on very few coins. Among choppy bars, 327 have no other coin with a 3-day return, 444 have 2 and 229 have 4. Only 699 have 7 or 8. So "nearly all coins rose" is often 2 of 2 in the early windows.
- **F8:** The near-total broad-rise give-back is large against the cost of a trade. In the over-90 % bucket the unusual move is +5.16 % per case over 5 days against a 0.33 % round trip. In the plan's full case set the unusual move is −0.02 % (t −0.03, 845 cases), against the same cost.

## Ideas
- `133-02.c1.g1.c1_choppy-near-total-rise-gives-back` (from F1, F2, F3, F4, F8): In a choppy market, a coin that has risen over the last 3 days while nearly all of the run's other coins rose with it falls back over the next 5 days. The give-back grows steeply as the share of other coins that rose alongside it approaches all of them, and is near nothing when only a bare majority rose.
- `133-02.c1.g1.c2_choppy-broad-rally-laggards-fall-back` (from F5, F2, F4): In a choppy market, after nearly all of the run's coins have risen over the last 3 days, a coin that rose less than the others over those days falls back over the next 10 days. The fall back is larger the smaller its own 3-day rise was against the others' mean rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

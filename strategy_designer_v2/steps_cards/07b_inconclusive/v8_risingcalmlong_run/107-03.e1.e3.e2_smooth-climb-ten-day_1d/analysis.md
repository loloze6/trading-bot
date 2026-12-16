---
line: 7.b inconclusive
backtest: 107-03.e1.e3.e2_smooth-climb-ten-day_1d
idea tested: 107-03.e1.e3.e2_smooth-climb-ten-day
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.2342 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but is too weak to tell from zero: the slope of the excess 10-day return on the forecast is +0.00206 with a day-clustered t of 1.01, on 259 rising-calm grid cases (161 with a positive forecast) falling on only 119 days, because rising calm covers just 12 % of the coins' days.
- **F2:** The effect is real in direction but buried in noise: the unusual move is +1.83 % per case (t 1.17 over 160 days), against a usual 10-day move of 17.06 % (strength 0.118); on the explore half the forecast's slope keeps the same sign at 5 days (t 1.21, 104 cases) and at 10 days (t 1.16, 104 cases), and fades to zero at 20 days (t 0.01, 96 cases).
- **F3:** The forecast sorts the 10-day excess return mostly by whether it is on at all, not by how high it is: the quartile with a zero forecast averages −3.19 %, while the three positive quartiles average +1.24 %, +4.99 % and +3.27 % (26 cases each), so the top forecasts do not earn the most.
- **F4:** Too few coins and periods carry the evidence for any narrower test to help: by coin the slope is flat on BTC (t 0.47, 44 cases) and ETH (t 0.20, 35), positive on XRP (t 3.18, 11) and negative on ZEC (t −0.96, 10); by year only 2021 shows it (t 2.91, 24 cases), against t below 0.73 everywhere else; ATOM and BCH have 1 and 3 cases.
- **F5:** The brief's steadiness reading adds nothing on this sample beyond the rise itself: the share of up days, with the 20-day return held fixed, has t 0.33 for the 10-day excess return (76 cases), and the two correlate 0.63.
- **F6:** The size is not the obstacle: the total move of +3.24 % per case is 10.2 times the 0.32 % cost of a trade, and the book over the regime's days already passes step 6 (Sharpe 1.38, Sharpe minus holding's +0.25). What is missing is enough independent rising-calm cases.

## Ideas
- `107-03.e1.e3.e2.b1_smooth-climb-more-coins` (from F1, F2, F4, F6): In a rising, calm market, the larger a coin's 20-day rise counted in its usual 20-day swings, the more it rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

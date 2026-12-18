---
line: 7.b inconclusive
backtest: 133-06.b2.b1.b3.d3_agitated-crash-laggard-hold_1d
idea tested: 133-06.b2.b1.b3.d3_agitated-crash-laggard-hold
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4219 USD
---
## Findings
- **F1:** Step 5's main measure is on the side the idea predicts but short of the bar: +1.28 % per case over 3 days, t 1.38, 327 cases on 143 days. On the explore half (w1–w18) the step-5-like cases give +3.88 %, t 2.51, 121 cases on 80 days. That implies roughly −0.3 % on the ~206 cases of the check half, so the effect is not steady across periods.
- **F2:** The effect lives in agitated markets. Crash-day laggards in agitated markets move +4.47 % over 3 days beyond drift (t 3.05, 133 cases, 84 days). In calm markets they move −0.63 % (t −0.62, 91 cases), and with the regime unknown +1.80 % (t 1.26, 78 cases).
- **F3:** The planned horizon is not where the effect peaks. In agitated markets the excess move is +2.37 % over 1 day (t 2.27), +4.47 % over 3 (t 3.05), +5.71 % over 5 (t 3.43) and +3.31 % over 10 (t 1.45).
- **F4:** The claimed grading by the market's fall is weak and uneven. Market falls deeper than −10 % give +8.57 % (t 3.22, 33 cases, 21 days), −10 to −7.5 % gives +1.45 % (t 0.52, 31 cases), and −7.5 to −5 % gives +3.86 % (t 1.79, 69 cases). The rank correlation of the 3-day excess with the market move is only −0.04, and with the lag −0.10.
- **F5:** The evidence is concentrated in few periods and coins. Window w17 holds 52 of 133 cases (+7.28 %, t 2.53) and the year 2021 holds 85, while 2018 is −9.86 % (5 cases). Only six coins carry agitated crash cases in the explore half, LTC the most (49 cases, +2.07 %, t 1.10).
- **F6:** The move is large against the cost of a trade, so the problem is too few clear cases, not size. The total move of +1.53 % per case is 4.4 times the 0.34 % cost and the unusual move is 3.7 times. The book has a Sharpe of 0.85 but fails only on Calmar (0.59 against 0.75), with 16 % of regime days in a position.

## Ideas
- `133-06.b2.b1.b3.d3.b1_agitated-crash-laggards-more-coins` (from F1, F2, F5, F6): In an agitated market, a coin whose one-day return drops further below the average one-day return of the other coins in its market, on a day when those other coins themselves fell sharply, rises over the next three days; the rise grows steeply with the size of the other coins' fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

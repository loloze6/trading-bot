---
line: 7.c no effect
backtest: 122-03_floor-break-after-many-tests_1d
idea tested: 122-03_floor-break-after-many-tests
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4423 USD
---
## Findings
- **F1:** Over the 1,219 rising-calm coin-days, a close below the prior 20-day low happened only 21 times (18 of them fresh), and on the plan's 5-day grid the 14 breaks gave an unusual short move of -0.63 % (t -0.26, 11 days), no better than the -0.67 % (t -0.82, 253 cases) of the other rising-calm days, so the break carries no 5-day information.
- **F2:** The market bounced the day after the break instead of sliding: the unusual short move over 1 day was -2.06 % (t -2.30, 39 cases on 29 days) after a close below the 10-day low and -1.40 % (t -2.28, 77 cases on 55 days) after a close below the 5-day low, against about 0 on the other rising-calm days (+0.02 %, t 0.13, 1,164 cases).
- **F3:** The floor does not hold as a floor but is reclaimed: in 11 of the 14 cases (78.6 %) the coin closed back above the broken 20-day low within 5 days, and those reclaiming cases had an unusual short move of -1.7 % over 5 days, against +3.4 % in the 3 cases that stayed under.
- **F4:** The fall shows later than the plan's horizon: over 20 days the unusual short move was +12.8 % (t 1.68, 9 cases on 8 days) after a 20-day-low break and +10.4 % (t 1.73, 22 cases on 18 days) after a 10-day-low break, against -2.8 % to -3.1 % on the other rising-calm days, positive in 2019, 2020 and 2021 (+2.0 %, +25.2 %, +7.1 %) and on BTC, ETH, XMR, XRP and ADA, with TRX the exception (-5.7 %, 4 cases).
- **F5:** The tested grading is not there at 5 days: the Spearman correlation of the held-touch count with the 5-day unusual short move was -0.24 (14 cases), and the depth under the 10-day floor had no grading of the 20-day move (Spearman 0.003, 22 cases).

## Ideas
- `122-03.c1_floor-break-slides-later` (from F4, F2, F3, F1): In a rising, calm market, when a coin's daily close falls below its lowest low of the previous 20 days, the coin falls over the next 20 days, and the fall is larger the more days in those 20 days the coin's low came close to that floor and the close ended back above it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

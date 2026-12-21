---
line: 7.g patterns
backtest: 133-04_heavy-volume-lower-sweep-reversal_4h
idea tested: 133-04_heavy-volume-lower-sweep-reversal
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4478 USD
---
## Findings
- **F1:** The tested lower sweep-and-reclaim bars are followed by a fall rather than a rise over the next 12 hours: −0.17 % excess per case (t −1.61, 5653 cases, 1512 days, strength −0.035). The lean stays negative at 24 hours (−0.10 %, t −0.62) and at 48 hours (−0.12 %, t −0.41). None of these can be told from 0, and the sign is the opposite of the brief's reversal.
- **F2:** The brief's grading is absent. Across volume-ratio quintiles of lower sweeps, the 12-hour excess runs −0.27 %, −0.15 %, −0.16 %, −0.13 %, −0.39 %, with no |t| above 1.93. Across pierce-depth quintiles it runs −0.19 % to −0.13 %, with no |t| above 1.80. Across close-back-distance quintiles it is not monotone (−0.19 %, −0.32 %, −0.42 %, −0.09 %, +0.02 %).
- **F3:** Upper sweeps (pierce above the prior 24-hour high, close back inside) show no fall either: +0.03 % over 12 hours (t 0.33, 5996 cases). Their quintiles by depth, by close-back distance and by volume show no lean back into the range. The heaviest-volume quintile rises +0.34 % (t 2.07), which is the direction of the sweep.
- **F4:** Bars that break above the prior 24-hour high and close beyond it rise +0.28 % over the next 12 hours (t 2.27, 5646 cases, strength 0.054). This gain is not stable:
- **F5:** Splitting lower sweeps by regime gives one large reading: −0.74 % in "rising, agitation unknown" (t −3.13, 704 cases). Every named regime is under |t| 1.6: rising calm −0.27 % (t −1.57), rising agitated −0.25 % (t −0.93), falling agitated +0.38 % (t 1.41). The large reading is therefore in a state no idea can name.
- **F6:** Across the other angles the largest readings were:

## Ideas
- No ideas: The brief's reversal is absent on both sides, with no grading by depth, close-back distance or volume (F1–F3). Every other pattern found across sweep types, horizons, quantiles, regimes, coins, hours, weekdays and prior-move sizes is either unstable across windows and horizons or no larger than chance after this many looks (F4–F6), so none stands out enough to found an idea.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

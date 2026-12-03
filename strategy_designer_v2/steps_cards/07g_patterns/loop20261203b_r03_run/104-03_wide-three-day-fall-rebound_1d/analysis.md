---
line: 7.g patterns
backtest: 104-03_wide-three-day-fall-rebound_1d
idea tested: 104-03_wide-three-day-fall-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4103 USD
---
## Findings
- **F1:** In the regime (rising agitated), a 3-day fall was followed by weakness, not by a rebound: over 5 days the tested idea's cases moved -1.82 % against the coin's normal drift (t -2.30, 428 cases on 291 days; total move -1.28 %, which is -4.0 times the 0.32 % cost of a trade), and in my own grid the cases closing lower than 3 days earlier averaged -2.97 % (t -1.18, 50 cases) against +2.69 % (t 1.28, 62 cases) for those closing higher.
- **F2:** Among the falls, a wider 3-day range did not lift the next 5 days: the slope of the drift-adjusted return on the 3-day range against the 20-day mean daily range was negative or nil on every offset of the 5-day grid (t -0.67, 0.18, -1.02, 0.01, -1.75; 35 to 50 cases each), and the Spearman rho was -0.13 on 50 cases; the step-5 slope was t 1.28 and the forecast-weighted mean was -0.16 %, so the book lost (Sharpe -0.02, yearly return -5.7 %).
- **F3:** When the 3 days closed higher, the same range ratio graded the next 5 days upward: Spearman rho +0.38 on 62 cases; slope t +2.17, +1.27, +0.43, -1.01, +1.59 on the five grid offsets (51 to 70 cases each); tercile means +3.18 %, +0.02 % and +7.40 % from narrow to wide.
- **F4:** The several-day stretch carried the effect beyond the single last day: with both the 3-day range and the last day's range in one regression on the rising 3-day cases, the 3-day range kept a positive coefficient (+0.044) and the last day's range turned negative (-0.027) (56 cases). The single-day range alone had quintile means of -1.7 %, +3.6 %, +3.8 %, +0.2 % and +0.8 % with no order (rho 0.09).
- **F5:** Across all regime cases the widest fifth of 3-day ranges (ratio 2.14 to 6.7) was followed by +6.29 % over 5 days (t 3.13, 20 cases), while the other four fifths ran +0.70, +1.66, +0.03 and -2.03 %. This is one cell among about fifty I looked at (returns over 1, 3, 10 and 20 days, the 1-day and 3-day ranges, nearness to the 20-day high, the close's place in its 3-day range, the volatility ratio, the distance to the 50-day mean, weekday, coin), so it counts only alongside F3. Nearness to the 20-day high reached t 2.05 on one grid offset and t 0.28 to 0.59 on the other four, which is not a finding.

## Ideas
- `104-03.g1_wide-three-day-rise-continuation` (from F3, F4, F5, F1, F2): In a rising, agitated market, when a coin closes higher than it did 3 days ago, the wider its high-to-low range over those 3 days against its average daily range over the past 20 days, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

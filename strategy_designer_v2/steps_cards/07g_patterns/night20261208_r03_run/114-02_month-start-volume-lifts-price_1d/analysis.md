---
line: 7.g patterns
backtest: 114-02_month-start-volume-lifts-price_1d
idea tested: 114-02_month-start-volume-lifts-price
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3920 USD
---
## Findings
- **F1:** In agitated regimes, the next-day return grows with the size of a one-day fall measured against the coin's 20-day daily swing. Across the four quartiles of down days, from largest fall to smallest, the excess next-day return is +132 bps (t 2.67 clustered by date, 228 cases, 121 dates), +108 bps (t 1.70), +25 bps (t 0.49) and −2 bps (t −0.04).
- **F2:** The strongest-fall quintile in agitated regimes (+125 bps next day, t 2.57, 345 cases, 173 dates) shows the same rebound in each trend. It is +105 bps in rising agitated (t 2.07, 262 cases, 153 dates), +131 bps in choppy agitated (t 1.49, 66 cases) and +147 bps in falling agitated (t 1.62, 66 cases).
- **F3:** That rebound is positive in every year from 2017 to 2021 (+97 to +154 bps) and on all 7 coins with cases (+45 to +209 bps).
- **F4:** The rebound does not survive at 3 days. On a non-overlapping 3-day grid, the fall quartiles give +201, −6, +100 and −101 bps, with no t above 1.0.
- **F5:** In calm regimes the same largest-fall quintile earns only +34 bps the next day (t 0.92). So the graded rebound belongs to agitated markets.
- **F6:** The brief's turn-of-month effect is weak in these bars. The last day plus days 1–2 of a month earn +63 bps excess next-day return (t 1.68 clustered, 748 cases, 187 dates), and day 3 earns −91 bps (t −1.40).
- **F7:** The brief's volume side shows no grading on the next day. Across all-day quintiles of the same-weekday volume ratio, the excess next-day return is +36, −12, +72, +26 and +6 bps, which does not rise with volume.
- **F8:** Calm days with middling moves (z quintiles 2–3) are followed by a falling next day: −66 bps (t −2.50) and −60 bps (t −2.26), and −91 bps in falling calm (t −2.91). This repeats the eight short strategies already held in falling calm, so it is not a discovery.

## Ideas
- `114-02.g1_rising-agitated-sharp-fall-rebound` (from F1, F2, F3, F4, F5): In a rising, agitated market, the larger a coin's one-day fall relative to its typical daily swing over the past 20 days, the more its price rises over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

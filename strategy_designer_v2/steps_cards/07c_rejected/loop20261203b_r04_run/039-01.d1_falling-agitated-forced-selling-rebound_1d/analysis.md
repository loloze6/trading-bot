---
line: 7.c no effect
backtest: 039-01.d1_falling-agitated-forced-selling-rebound_1d
idea tested: 039-01.d1_falling-agitated-forced-selling-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4101 USD
---
## Findings
- **F1:** In the explore half, in falling agitated markets, the next-day excess return is not graded by the tested product. The slope on the forecast has t 0.80 (195 cases, 89 days), and the slope on the raw fall × low-close product has t 1.08 (143 cases, 63 days), which matches the verdict's t 0.93.
- **F2:** The rise sits only in the largest products rather than growing steadily with them. On falling agitated down days, the next-day excess return by product quintile is:
- **F3:** The two features work together, as the brief says:
- **F4:** The effect shows more clearly over two days than over one:
- **F5:** The large-product days are specific to falling agitated markets. On days with the same high product, the next-day excess return is:
- **F6:** The strongest cases point the same way on every coin and in every year:
- **F7:** The tested forecast takes every down day in the regime as a case: 0 down days in falling agitated have a forecast ≤ 0. Diluted by the many small falls, its move is +0.12 % total and +0.03 % unusual per case, against a 0.33 % cost per trade. The top two product quintiles move about +1.9 % to +2.0 % next day, roughly six times the cost.

## Ideas
- `039-01.d1.c1_forced-selling-two-day-rebound` (from F2, F3, F4, F5, F6, F7): In a falling, agitated market, the larger a one-day fall against the coin's 30-day standard deviation of daily returns, and the nearer that day's close sits to its low within the day's range, the larger the rise over the next two days; the rise grows with the two together.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

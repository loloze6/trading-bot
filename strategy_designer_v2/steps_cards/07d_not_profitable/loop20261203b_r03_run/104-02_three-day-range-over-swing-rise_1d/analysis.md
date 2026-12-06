---
line: 7.d confirmed, not profitable
backtest: 104-02_three-day-range-over-swing-rise_1d
idea tested: 104-02_three-day-range-over-swing-rise
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6229 USD
---
## Findings
- **F1:** The Calmar failure comes from a single fall. On the explore half, the book's regime-day chain has its deepest fall at -24.2% (285 days; actual yearly +40.7%, Calmar 1.68). Of that fall's 23 days, 22 are in w15 and sum to -22.0%. They sit on XRP (book -19.5%, coin -62.5% summed over 13 coin-days) and XMR (book -5.0%). On those days, against the rest of the regime days:
- **F2:** The gain and the fall sit on different days. A book that keeps only the coin-days whose close is in the upper half of its 3-day range has a yearly +0.8%, a Sharpe of 0.16 and a deepest fall of -22.5%. The full book has a yearly +40.7%, a Sharpe of 1.01 and a deepest fall of -24.2%. So the upper-half days carry almost the whole fall and none of the gain, and the gain comes from days when the close sits in the lower half of the range.
- **F3:** The range's grading lives where the close sits low in its 3-day range.
- **F4:** The effect is concentrated in the widest stretches and grows with the horizon.
- **F5:** The losing coin-days (book under -3%) are the most stretched and the most heavily held: mean stretch 5.25 against 2.76, position 0.51 against 0.34. Halving the position when the stretch is above 4 raises the explore-half Calmar from 1.68 to 3.29 (deepest fall -16.2%, Sharpe 1.58).
- **F6:** Staying flat when the 20-day return is negative raises Calmar to 7.7, but that condition is an effect of its own, not a repair.

## Ideas
- `104-02.d1_stretch-with-close-near-low` (from F2, F3, F1): In a rising, agitated market, the wider a coin's high-to-low range over the last 3 days, measured against the volatility of its daily returns over the past 20 days, while its close sits in the lower part of that 3-day range, the larger its rise over the next 5 days.
- `104-02.d2_range-stretch-ten-day-rise` (from F4, F5): In a rising, agitated market, the wider a coin's high-to-low range over the last 3 days, measured against the volatility of its daily returns over the past 20 days, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.d confirmed, not profitable
backtest: 103-01.g1.b2_range-multiple-three-day-lift_1d
idea tested: 103-01.g1.b2_range-multiple-three-day-lift
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6015 USD
---
## Findings
- **F1:** The Calmar failure comes from one fall. The book's deepest fall on its regime days was -28.7% and lasted 96 regime-days, all of them in w18. Over w18 the book summed -23.0% (holding -29.9%), mostly from BCH (-36.9%, holding -87.3%) and XMR (-25.1%, holding -28.8%). No other window fell more than 20.4%.
- **F2:** The book's worst 5% of coin-days came after up days. On those days it held more (allocation 0.88 against 0.62 on all held days), after wider days (range multiple 1.63 against 1.32), after up closes (+0.91% against +0.25%) and after stronger 5-day runs (+3.3% against +1.9%).
- **F3:** On the 3-day grid in choppy calm, only wide days that closed down are followed by a rise.
- **F4:** Keeping only the signals of wide days that closed down (an approximate gross rebuild of the book) roughly halves the deepest fall and removes the w18 loss.
- **F5:** The rise shows best over about 5 days, not 3 or 10.
- **F6:** The rise does not keep growing at the widest days, and capping the widest days does not help.

## Ideas
- `103-01.g1.b2.d1_wide-down-day-lifts` (from F1, F2, F3, F4): In a choppy, calm market, on a day that closed lower, the larger the day's high-to-low range as a multiple of the coin's average daily range of the past 20 days, the larger the coin's rise over the next 3 days.
- `103-01.g1.b2.d2_wide-day-five-day-lift` (from F5, F1): In a choppy, calm market, the larger a day's high-to-low range as a multiple of the coin's average daily range of the past 20 days, the larger the coin's rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

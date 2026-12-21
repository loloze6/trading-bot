---
line: 7.b inconclusive
backtest: 133-03.g1.b1.d2_deep-choppy-fall-rebound_1d
idea tested: 133-03.g1.b1.d2_deep-choppy-fall-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2311 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but falls short of the bar: the forecast-weighted mean next-day excess return is +0.31 % with t 1.67 over 3377 cases on 1681 days. The supporting check passes (top third minus bottom third +0.51 %). On the explore half alone, the same measure is +0.42 % with t 1.06 over 1139 cases on 677 days.
- **F2:** The rise is graded as the idea says and lives in the deeper falls.
- **F3:** The effect is drowned by the many shallow falls, which carry the cases but no rise.
- **F4:** The effect is positive on most coins and years but no single slice is strong enough on its own.
- **F5:** One day is the idea's horizon and its best one.
- **F6:** More data is available than the test used.

## Ideas
- `133-03.g1.b1.d2.b1_deep-choppy-fall-more-coins` (from F1, F2, F6): In a choppy market, a down day is followed by a rise over the next day that grows with the square of the day's fall measured in the coin's usual daily move over the past 60 days, so a fall of a few usual moves is followed by a large rise and a fall of a fraction of one by almost none.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

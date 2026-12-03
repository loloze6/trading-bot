---
line: 7.b inconclusive
backtest: 103-02.g1.d1.e2_calm-chop-width-five-day-lift_1d
idea tested: 103-02.g1.d1.e2_calm-chop-width-five-day-lift
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2350 USD
---
## Findings
- **F1:** The test's own result points the way the idea predicts but stops just short of the bar: the slope t is 1.94 on 537 choppy-calm grid cases (268 with a positive forecast), and top-third minus flat is +2.14 %. The explore half re-measures this with the same forecast at 5 days as a slope t of 1.95 on only 88 cases.
- **F2:** The gradient comes mostly from narrow days being followed by weak days, not from wide days ranking among themselves. In the explore half's choppy-calm 5-day cases:
- **F3:** The effect is small and spread thin rather than absent or concentrated:
- **F4:** The idea's own horizon is not the wrong one. The choppy-calm slope of excess return on the range ratio has t 2.24 at 1 day (n 451), 1.30 at 3 days, 2.20 at 5 days and 0.85 at 10 days. The 5-day plan sits where the effect shows, and the weakness is the number of independent cases.
- **F5:** The day's direction does not drive the effect, as the brief says. The slope of the 5-day excess on the day's own open-to-close return is -0.011 (t -0.05). The range-ratio slope is t 2.50 after down-closing days (n 52) and t 0.48 after up-closing days (n 36), so a wide down day is not followed by a fall.
- **F6:** The test ran on far fewer coins than the data offers:

## Ideas
- `103-02.g1.d1.e2.b1_calm-chop-width-lift-more-coins` (from F1, F3, F4, F6): In a choppy, calm market, the next 5 days' return grows with how much wider the day's high-to-low range is than the coin's average daily range of the past 20 days, whichever way the day closed. The narrowest days come before the weakest 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

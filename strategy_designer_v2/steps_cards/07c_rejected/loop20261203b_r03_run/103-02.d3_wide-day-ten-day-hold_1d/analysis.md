---
line: 7.c no effect
backtest: 103-02.d3_wide-day-ten-day-hold_1d
idea tested: 103-02.d3_wide-day-ten-day-hold
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4140 USD
---
## Findings
- **F1:** At the plan's own 10-day horizon, wider days are not followed by more rise in rising agitated bars. The slope of the 10-day excess return on width has t −0.13 (50 grid cases), and wide days gain +4.05 % against +4.53 % for narrow days. This matches step 5's t −0.29 on 156 cases. The effect is absent where it was measured.
- **F2:** At a 3-day horizon the effect appears, graded, on the grid at positions 0, 3, 6, … (170 independent cases):
- **F3:** The 3-day effect is fragile to where the grid starts. With grid offsets 1 and 2, the width slope t is −0.61 and −0.66. The wide-minus-narrow gap is +3.97 points at offset 1 and −1.58 points at offset 2. On all bars (overlapping, information only), the width quintiles still rise in order:
- **F4:** The grading holds coin by coin at 3 days, with wide minus narrow in each coin:
- **F5:** Down days carry the width effect at least as much as up days. The 3-day slope on width has t 1.68 on down days (78 cases) and t 1.05 on up days (92 cases). The brief's "either way" claim is not contradicted.
- **F6:** The plan's extra condition (close above its close 20 days earlier) did not help the 10-day effect.

## Ideas
- `103-02.d3.c1_wide-day-three-day-rise` (from F1, F2, F4, F5): In a rising, agitated market, while the coin's close stands above its close of 20 days earlier, the wider a day's high-to-low range is against the standard deviation of its daily returns over the past 20 days, the larger the coin's rise over the next 3 days.
- `103-02.d3.c2_ranked-wide-day-rebound` (from F2, F3, F5, F6): In a rising, agitated market, the higher a day's high-to-low range ranks among the coin's own recent days, measured against the standard deviation of its daily returns over the past 20 days, the larger the coin's rise over the next 3 days, whether the day closed up or down.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

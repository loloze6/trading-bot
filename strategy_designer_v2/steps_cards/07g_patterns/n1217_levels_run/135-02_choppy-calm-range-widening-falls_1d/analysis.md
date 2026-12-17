---
line: 7.g patterns
backtest: 135-02_choppy-calm-range-widening-falls_1d
idea tested: 135-02_choppy-calm-range-widening-falls
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4291 USD
---
## Findings
- **F1:** The tested idea's grading is absent in choppy calm. On the non-overlapping 10-day grid, the excess 10-day return was -2.54 %, -2.62 % and -1.53 % in the low, middle and high widening terciles (30, 29 and 30 cases). The Spearman correlation of widening with excess return was 0.006 (p 0.95, 89 cases), so the largest widening was followed by the smallest fall, not the largest.
- **F2:** Choppy calm grid bars drifted down whatever the widening: -2.23 % excess over 10 days, t -1.68, 89 cases. No other regime showed a negative widening grading that holds up: rising agitated had rho -0.17 (p 0.06, 118 cases), and choppy unknown had rho -0.58 on only 18 cases. The fall the brief predicts is the regime's drift over these years, not the widening's effect.
- **F3:** Falling calm grid bars fell 2.57 % beyond drift over 10 days (t -2.19 plain, but -1.48 with each day's cases pooled, 139 cases on 67 days). The fall was concentrated in 2018 (-8.1 %, 53 cases) and 2019 (-3.5 %, 51 cases), while 2020 rose 10.5 % (18 cases). It ran the opposite way to the brief: narrowing ranges fell 5.16 % (pooled t -2.25, 36 days) against 2.13 % for widening ranges (t -0.90). Even so, widening against excess return had rho 0.06, p 0.54, so the grading cannot be told from chance, and falling calm short is already held by 8 strategies.
- **F4:** Across all coin-days, the next day's excess return falls steadily with where the day closed in its high-to-low range:
- **F5:** After the weakest fifth of prior-day returns, the next day earned +0.84 % excess (t 4.48, 1437 days), while the other four fifths ranged from -0.37 % to -0.12 %. This is a one-day rebound after a sharp down day, already widely held as long rebounds in the map.
- **F6:** The book did not earn in its own regime. Its held choppy-calm coin-days returned -0.15 % a day (t -0.79, 369 days), against a 10-day unusual move of -1.50 % per case (t -1.32). At 0.33 % per round trip, no tuning of this idea's holding or threshold makes it pay.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `135-02.g1_close-position-next-day-fade` (from F4, F5): The nearer a coin's daily close sits to that day's high, the more it falls over the next day; and the nearer the close sits to the day's low, the more it rises.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

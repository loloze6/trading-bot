---
line: 7.g patterns
backtest: 133-06_rise-under-low-funding-squeezes_1d
idea tested: 133-06_rise-under-low-funding-squeezes
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5393 USD
---
## Findings
- **F1:** Across the 1,273 non-overlapping 3-day cases on all bars, funding's distance from its own 90-day level carries no graded information about the next 3 days: the quintiles of the funding z-score give unusual moves of +1.48 %, +0.89 %, -0.90 %, -0.50 % and +0.87 % (lowest to highest funding, every |t| ≤ 1.14, 52 to 77 days each), and the rank correlation with strength is -0.022 (n 953). The 90-day gap gives +0.027 (n 953).
- **F2:** The funding slope does not show up in any trend regime either: at 3 days the slope of strength on the funding z-score is -0.079 (t -1.08, 93 days) in choppy, -0.028 (t -0.39, 56 days) in falling and +0.054 (t 0.69, 111 days) in rising. At 5 days all three |t| are ≤ 0.76, and the 7-day mean of funding gives no |t| above 1.22.
- **F3:** The tested situation lost money before costs. Its cases' unusual move was -0.46 % per 3 days (t -1.65, 1,062 days) and their total move was -0.14 %, against a trade cost of 0.33 %. The book's bar gain was -5.0 bps per bar in rising bars (1,767) and -2.7 bps in choppy bars (1,289).
- **F4:** The only grouping that came near significance was the coin's 20-day swing against its 90-day median.
- **F5:** Every other angle stayed within noise.

## Ideas
- No ideas: Over about 60 groupings and slopes, funding's gap from its own past shows no graded effect in any regime or horizon (F1, F2, F5). The only borderline pattern, low recent swing preceding better 3-day moves (F4), has a strongest t of 2.65 in one of many cells and a weak overall slope, so it does not stand out from chance. It also sits in choppy/calm territory already held by the regime map.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 134-02_large-down-day-next-rise_1d
idea tested: 134-02_large-down-day-next-rise
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4364 USD
---
## Findings
- **F1:** The next-day excess return (over the coin's mean daily return) rises with the size of the last day's move in either direction, measured in 20-day standard deviations: 67 bp per unit of |z| (t 3.19, 9273 cases, 1814 days), split as 84 bp per unit on down days (t 2.20, 4541 cases) and 59 bp per unit on up days (t 2.50, 4719 cases). The extremes show it: z ≤ -2.5 is followed by +190 bp (88 cases) and z > 2.5 by +183 bp (178 cases), while small up days of 0 to 0.75 are followed by -33 bp (t -1.99).
- **F2:** The down-day gradient is concentrated in choppy trend. There it is 152 bp per unit of fall depth (t 2.37, 1017 cases, 599 days) and is the same in both halves of the windows: 151 bp (t 2.58) in w1-w9 and 152 bp (t 1.87) in w10-w18. In rising trend it is 98 bp (t 1.29), and in falling trend 30 bp (t 0.89). Choppy days with z ≤ -1.5 are followed by +217 bp (t 2.35, 141 cases), positive in 8 of 8 coins with at least 10 cases.
- **F3:** The down-day gradient also depends on where the day closed in its range. Down days closing in the lowest third of their range carry 118 bp per unit of depth (t 2.46, 2396 cases), while down days closing higher carry 27 bp (t 0.55, 2144 cases). The large down days closing low are followed by +203 bp (t 1.84, 407 cases), and those closing mid-range by -11 bp (94 cases).
- **F4:** The up-day gradient lives in rising trend: 82 bp per unit (t 2.31, 2057 cases), and days with z ≥ 1.5 are followed by +159 bp (t 2.55, 306 cases, both halves t 1.87 and 1.98). It is absent in falling trend (-3 bp per unit, t -0.12) and in choppy trend (10 bp, t 0.35). This rising-up-shock continuation is already held on the map (135-01, rising market shock next rise).
- **F5:** The book's gain sits on rare days and not on the graded body. Its 2 % best days sum to +26,534 bp and its 2 % worst days to -27,564 bp, against +19,555 bp in total. The average case's unusual move is +0.05 % (t 0.40), against a cost of 0.28 % per trade. Only large shocks (z beyond ±1.5, +150 to +220 bp next day) move more than a trade costs.

## Ideas
- `134-02.g1_choppy-deep-fall-next-rise` (from F1, F2, F5): In a choppy market, the deeper the last day's fall against the coin's 20-day standard deviation of daily returns, the larger the coin's rise over the next day.
- `134-02.g2_deep-low-close-fall-rebound` (from F1, F3, F5): The deeper the last day's fall against the coin's 20-day standard deviation of daily returns, and the nearer that day closed to its low, the larger the coin's rise over the next day.
- `134-02.g3_two-sided-shock-next-day-rise` (from F1, F5): The larger the last day's move in either direction against the coin's 20-day standard deviation of daily returns, the larger the coin's rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.c no effect
backtest: 110-01.e1.e1_raw-stretch-age-rebound_1d
idea tested: 110-01.e1.e1_raw-stretch-age-rebound
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4556 USD
---
## Findings
- **F1:** The tested idea's effect does show when the stretch is counted from the regime columns (days in a row falling agitated, cut at the window's edges). On the non-overlapping grids, the excess return in usual-move units has a day-clustered slope on that count with t 2.45 at 1 day (406 cases, 223 days), 2.10 at 3 days (135 cases), 2.10 at 5 days (79 cases, 42 days) and 2.69 at 10 days (39 cases, 21 days). Against this, the verdict found slope t 0.23, and the plan's `stretch_age` column could not be read on any falling agitated bar (100 % missing). The verdict's near-zero result may therefore come from the count it used, not from the market.
- **F2:** The rise is a step after the first three weeks of the stretch rather than a straight line. Over 5 days, the mean raw excess is -1.4 % for days 1 to 10 (t -0.79, n 21) and -0.5 % for days 11 to 20 (t -0.22, n 20), against +4.7 % for days 21 to 40 (t 2.33, n 28) and +6.7 % past day 40 (t 2.11, n 10). Over 10 days the figures are -5.0 %, -3.3 %, +12.2 % (t 2.85, n 14) and +10.4 % (n 5).
- **F3:** The late-stretch rise holds everywhere the split can be read. At 5 days, in usual-move units, cases past day 20 beat the earlier ones on BTC (+0.32 vs +0.09, 15/17 cases), LTC (+0.44 vs -0.09, 17/16) and ZEC (+0.52 vs -0.82, 6/4). It also holds in every year: 2019 (+0.48 vs -0.20), 2020 (+0.44 vs -0.07) and 2021 (+0.36 vs -0.22).
- **F4:** The brief's own situation, the long lower shadow, is followed by a smaller rise, not a larger one. At 5 days the slope of the excess on shadow/ATR has t -2.41 (76 cases, 39 days), and the top shadow quartile averages -0.15 usual moves against +0.30 to +0.43 for the shorter ones. On all falling agitated days, the 5-day excess falls from +1.75 % for the shortest-shadow tercile to +1.28 % for the longest. At 1 and 3 days the slope is flat (t -0.56 and -0.02).
- **F5:** A shallower fall from the 60-day high is followed by a larger 5-day rise. In usual-move units, the deepest tercile averages +0.03, the middle +0.23 and the shallowest +0.35 (70 cases). The slope's t is 1.35 at 5 days and 1.46 to 1.58 at 1 and 3 days, so this cannot be told from noise.

## Ideas
- `110-01.e1.e1.c1_stretch-age-ten-day-rebound` (from F1, F2, F3): In a falling, agitated market, the more days in a row the coin has stayed falling and agitated, the larger its rise over the next 10 days. Each further day of the stretch, counted in plain days, adds to the rise, so the first ten days are the weakest and stretches past a month the strongest.
- `110-01.e1.e1.c2_stretch-age-next-day-rise` (from F1, F2): In a falling, agitated market, the more days in a row the coin has stayed falling and agitated, the larger its rise over the next day. Each further day of the stretch, counted in plain days, adds to the rise.
- `110-01.e1.e1.c3_short-shadow-beats-long` (from F4): In a falling, agitated market, the shorter a day's lower shadow against the coin's usual daily range, the larger the coin's rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

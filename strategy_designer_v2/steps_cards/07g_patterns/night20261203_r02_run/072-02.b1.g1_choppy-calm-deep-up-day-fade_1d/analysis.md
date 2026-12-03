---
line: 7.g patterns
backtest: 072-02.b1.g1_choppy-calm-deep-up-day-fade_1d
idea tested: 072-02.b1.g1_choppy-calm-deep-up-day-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3622 USD
---
## Findings
- **F1:** In the explore half, across all choppy calm coin-days, the next-day return sits below the coin's all-window mean by -46.7 bps, with t -2.03 (487 coin-days on 350 days); this is a fall shared by the whole regime, not one that grows with any situation.
- **F2:** Depth below the 20-day high grades the next-day fall as the brief says: quintiles from deepest to shallowest give -82.5, -37.2, -43.5, -14.6 and -2.9 bps, but no quintile reaches |t| 1.2 (t -1.19 at the deepest, 67 days).
- **F3:** The depth effect sits on up days only: the deepest up-day tercile gives -144.5 bps (t -1.89, 72 cases), the middle -42.1 bps and the shallowest -35.5 bps, while the down-day terciles give +7.0, -8.1 and +22.7 bps (all |t| < 0.4); this is the tested idea's own situation, and over all windows step 5 found it at t +0.24, so it does not hold up.
- **F4:** Closes at the top of the day's range (close-location top quintile, mean 0.90) are followed by -141.3 bps (t -2.15, 79 days); the other quintiles give -53.4, +16.6, -42.1 and -16.5 bps, so the response is not graded.
- **F5:** A strong 3-day rise in units of the 20-day swing (top quintile, mean 2.67) is followed by -89.0 bps (t -1.66), and the next quintile by -69.1 bps (t -1.39); the lower three give -20.8, +13.0 and -14.8 bps, which is suggestive but within noise.
- **F6:** The other angles show no stand-out pattern: weekday (only Thursday reaches t -2.22 of 7 days), year (all |t| < 1.9), coin (all |t| < 1.7), window (only w12 reaches t -2.04 of 9 windows), 10-day return, distance from the 20-day low, day range, swing ratio and volume.
- **F7:** The tested book's mean position gain is +11.6 bps a day on w18 and +47.1 bps on w13, but every per-case move here is below the 0.34 % cost of a trade except the top close-location and deepest up-day cells, and those are not significant.

## Ideas
- No ideas: Across about 60 groupings (forecast depth, 1-, 3- and 10-day moves, close location, range, swing ratio, volume, up/down day, weekday, year, coin, window), the best cell reaches only |t| 2.2, which is no more than chance gives among that many looks; the one graded pattern (depth on up days, F3) is the tested idea itself, already found to be no effect over all windows.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

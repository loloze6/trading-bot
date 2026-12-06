---
line: 7.g patterns
backtest: 103-02.b2_low-close-rebound-more-coins_1d
idea tested: 103-02.b2_low-close-rebound-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6112 USD
---
## Findings
- **F1:** In choppy agitated bars, the next-day excess return rises with the close's location in the day's range on every day, not only down days: day-clustered slope t 3.06 over 659 cases. The quintile with the close nearest the high returns -1.34 % (t -3.0, 132 cases) and the quintile nearest the low +1.78 % (t 2.89, 132 cases).
- **F2:** The close-location effect also holds on up days alone (slope t 2.40, 350 cases), a situation the tested idea's down-day veto excluded. Its weak end is stable across window halves: a close near the high is followed by -1.46 % (t -2.03, 38 cases) in w1–w13 and -1.39 % (t -2.03, 98 cases) in w14–w18.
- **F3:** The fall scaled by the coin's 30-day daily swing grades the next day in choppy agitated bars (slope t 2.36, 606 cases). The bottom quintile (z under -0.63) gives +1.98 % (t 2.78, 122 cases), and the ordinary middle quintiles give -0.52 % to +0.22 %. The extreme bins grow: z from -1.5 to -1 gives +3.54 % (t 1.91, 33 cases) and z under -2 gives +7.90 % (t 1.42, 11 cases).
- **F4:** Fall size and close location each carry part of the rebound. Falls that close near the low (fall tercile × low-close tercile) give +1.35 % (t 2.16, 156 cases, 111 days), while mid-size days closing near the low give +0.07 % (t 0.09, 42 cases).
- **F5:** The rebound after the deepest scaled falls needs agitation, not chop alone. Deep falls (bottom fifth of z, all regimes) give +2.03 % in choppy agitated (t 2.78) and +1.81 % in falling agitated (t 3.19). They give only +0.18 % in choppy calm (t 0.37), -0.07 % in falling calm (t -0.22) and +0.18 % in rising calm (t 0.42). Falling agitated is already held on the map (047-01.b1, 041-03).
- **F6:** The rebound does not extend past one or two days. On the non-overlapping 3-day grid, the bottom quintile of the 3-day scaled return gives -0.20 % (t -0.11, 41 cases). On the 2-day grid, z between -1.5 and -1 still gives +7.1 % (t 1.91, 15 cases).
- **F7:** The book's edge sits where it holds a position: in-position choppy agitated bars give +0.95 % excess next day (t 2.29, 302 cases) against +0.02 % when flat (t 0.04, 357 cases). Yet this per-case move is only about 1.3 times the 0.30 % trade cost, while the scaled-fall tail of F3 moves several times the cost.
- **F8:** Not ideas, with what was looked at: Tuesdays show +2.47 % (t 3.47, 93 cases), positive in both halves (t 2.00, 2.08), but this is one weekday out of seven and it is not graded. The distance of the close above the low scaled by the swing shows nothing (slope t 0.56). The 7-day and 20-day returns, the day's range scaled by the swing, and volume against its 30-day mean show no reliable grading (all |t| < 1.7).

## Ideas
- `103-02.b2.g2_scaled-fall-pinned-low-rebound` (from F3, F4, F6, F7): In a choppy, agitated market, the larger a coin's one-day fall measured against its usual daily swing over the past 30 days, and the nearer that day's close sits to the day's low, the larger its rise over the next day.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `103-02.b2.g1_choppy-agitated-low-close-any-day` (from F1, F2): In a choppy, agitated market, on any day, up or down, the nearer a coin's close sits to the day's low within the day's range, the larger its rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

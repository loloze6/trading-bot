---
line: 7.g patterns
backtest: 064-01.g2.c1.c1.c1_early-phase-volume-growth-5-days_1d
idea tested: 064-01.g2.c1.c1.c1_early-phase-volume-growth-5-days
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3945 USD
---
## Findings
- **F1:** In rising agitated markets the backtest's trades split by side: 91 long trades made a mean of +5.41 % net (sd 17.8) and 87 short trades lost a mean of −2.97 % (sd 16.6), so the short side, betting on grown volume, lost money in this box.
- **F2:** Without the six-week restriction, 30-day volume growth (log of the last 30 days' mean volume over the 30 before) relates to the excess 5-day return in rising agitated markets with a day-clustered slope of −0.035 per standard deviation, t −1.71 (121 cases, 73 days), so it is negative but cannot be told from 0. In rising calm markets the same slope is +0.017, t +1.03 (97 cases, 46 days).
- **F3:** In rising agitated markets a wider daily range is followed by a lower excess 5-day return, falling steadily from +1.77 % in the narrowest quintile to −3.18 % in the widest (n ≈ 55 each), but the day-clustered t is only −1.30 (272 cases, 159 days). The yearly rank correlations are −0.055, +0.086, −0.195 and −0.142, and 4 of 5 coins are negative, so the pattern is not steady.
- **F4:** In rising agitated markets, distance below the 20-day high predicts the excess 5-day return with t +1.85 (231 cases, 134 days). The quintiles run from −1.47 % (deepest below the high) to +6.59 % (at the high), but most of this comes from the long end at the high. That is the nearness-to-high effect the map already holds in rising markets (034-01, 034-01.b1).
- **F5:** The other angles stay inside chance once the day-clustered t is used: the 5-day return (t 1.61), the volatility-scaled pullback (t 1.30), the 5-day mean range (t −1.35), relative volume (raw t 0.49) and the next-day return by weekday. Sunday's +1.31 % (n 197) is long and isolated, Tuesday's and Saturday's −0.4 % are not significant, and there were about 15 angles in all.

## Ideas
- No ideas: In rising agitated markets, every short-side pattern I examined (volume growth, wide-range days, distance below the recent high) has a day-clustered t under 2 and is inconsistent across years or coins, and the only steadier pattern is the long-side nearness-to-high effect already on the regime map, so nothing stands out enough to found a short idea.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

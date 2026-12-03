---
line: 7.g patterns
backtest: 103-02_long-below-mean-decline-rise_1d
idea tested: 103-02_long-below-mean-decline-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3701 USD
---
## Findings
- **F1:** In the falling agitated regime (53 non-overlapping 5-day cases on 33 days, grid offset 0), the fewer days since the coin's 20-day low, the larger its excess 5-day return. Spearman rho is -0.455 and the day-clustered slope t is -2.92. Excess return falls from +16.1 % (low 0–2 days ago, 4 cases) to +11.1 % (3–6 days, 6 cases), -0.6 % (7–12 days, 9 cases) and +0.8 % (13–20 days, 28 cases).
- **F2:** The days-since-low slope is negative on all five grid offsets, with day-clustered t of -2.92, -0.77, -0.95, -1.44 and -1.79 and rho from -0.20 to -0.46. Only offset 0 reaches |t| ≥ 2, and twelve features were scanned, so the pattern is suggestive, not strong.
- **F3:** Cases split at the median of days since the 20-day low favour a fresh low on every coin: LTC +6.6 % vs +0.7 %, XMR +9.1 % vs -7.8 %, XRP +20.2 % vs -7.2 %, ZEC +2.6 % vs -4.0 %. The same holds in 3 of 4 windows (w10, w13, w17; w14 reverses, -1.6 % vs +4.5 %).
- **F4:** The tested age of the run below the 200-day mean does not grade the move. Its day-clustered t is 0.20 to 0.89 across the five offsets, it adds t 1.83 alongside days-since-low and swing in a joint fit, and step 5's slope t is -0.77 on 371 cases. The brief's own falsifier, time since the last low, grades the move instead.
- **F5:** Depth does not grade the move either: the distance from the 20-day low has t -0.57 to 0.74 and the 10-day return has t -0.61 to 1.24 across offsets. So the effect in F1 is about how recent the low is, not how far the coin has fallen or bounced.
- **F6:** A higher 20-day swing goes with a smaller excess return, but less reliably. Its t is -0.94 to -1.79 across offsets, its terciles run +8.4 %, +4.1 % and -2.9 % (offset 0), and it correlates 0.25 with days since the low.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `103-02.g1_fresh-low-agitated-rebound` (from F1, F2, F3, F4, F5): In a falling, agitated market, the fewer days since the coin's lowest low of the past 20 days, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.c no effect
backtest: 064-01.g2.c1.c1_early-phase-volume-growth-falls_1d
idea tested: 064-01.g2.c1.c1_early-phase-volume-growth-falls
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5889 USD
---
## Findings
- **F1:** In rising agitated markets the coins rose strongly. On the explore windows, the mean total move over all rising-agitated grid cases was +7.98 % over 10 days (t 2.54, 58 cases) and +2.56 % over 3 days (t 3.48, 205 cases). A short faces a strong drift in this market, and the book's −0.39 % total move per case did not cover a 0.29 % trade.
- **F2:** Across the whole rising-agitated market, the volume relation runs the way the brief says, but only as "rises less", not as a fall. The shrunk-volume tercile gained +11.09 % unusual over 10 days, against +0.46 % for the grown tercile (Spearman −0.18, 58 cases). At 3 days the shrunk tercile gained +2.71 % (t 2.20, 31 days). The grown tercile was still above the coin's drift at every horizon, so it gives no short on its own.
- **F3:** The tested situation, raw volume growth in a run's first 42 days, does show falls. The test missed them, probably because it scored volume growth against its own last 60 values rather than raw.
- **F4:** The volume effect differs by coin and year (10-day Spearman between volume growth and the unusual move).
- **F5:** Off the volume theme, inside the same box, recent weakness kept going.

## Ideas
- `064-01.g2.c1.c1.c1_early-phase-volume-growth-5-days` (from F3, F2, F1): In a rising, agitated market, the more a coin's total volume over the last 30 days has grown against the 30 days before, the lower its return over the next 5 days, only while the coin entered this market within the last six weeks.
- `064-01.g2.c1.c1.c2_weakness-continues-in-rising-agitation` (from F5, F1): In a rising, agitated market, the more a coin has fallen over its last 10 days, the more it falls over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

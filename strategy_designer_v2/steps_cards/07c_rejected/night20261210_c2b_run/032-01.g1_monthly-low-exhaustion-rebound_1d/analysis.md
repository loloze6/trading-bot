---
line: 7.c no effect
backtest: 032-01.g1_monthly-low-exhaustion-rebound_1d
idea tested: 032-01.g1_monthly-low-exhaustion-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4089 USD
---
## Findings
- **F1:** The tested 3-day effect is absent. Step 5 found signal-minus-other +0.45 % with Welch t 0.41 on 65 non-overlapping signal cases. In the explore half, falling-agitated bars closing under their prior 30-day low numbered only 10 (3 on the 3-day grid), and the grid difference was +1.8 % with t 0.36.
- **F2:** What the market did instead was rise on almost every falling-agitated bar, signal or not. Over 392 such bars the coin rose +1.9 % over 3 days (55 % up), +3.2 % over 5 days (60 % up) and +5.8 % over 10 days (67 % up). The 3-day grid return on the regime's other bars was a similar +2.6 % (96 cases).
- **F3:** The rebound after a close at or near the monthly low shows over 10 days rather than 3. Bars under the prior 30-day low rose +21.8 % over 10 days (10 bars, 100 % up), and bars 0–5 % above it rose +13.4 % (26 bars, 96 % up). Bars 5 % or more above it rose +6.9 % (253 bars, 72 % up); these bars overlap.
- **F4:** On the non-overlapping 10-day grid of falling-agitated bars, the distance of the close above its prior 30-day low predicts the next 10 days negatively (slope −0.36, t −2.22, 31 cases), so the closer to or below the low, the larger the rise. The same slope is flat at 3 days (t −0.66, 99 cases) and 5 days (t −1.06, 61 cases).
- **F5:** The number of closes under the prior 30-day low in the last 10 days grades the rise positively at every horizon. On the non-overlapping grids the slope has t 2.14 at 3 days (127 cases), 2.49 at 5 days (77 cases) and 2.37 at 10 days (39 cases), with r rising from 0.19 to 0.36.
- **F6:** The book acted on 4 trades in the explore half, ETH −1.04 % net on average (2 trades) and LTC +4.90 % (2 trades), each held 2–2.5 days. It caught at most a sixth of the 10-day move per case (total 3-day move +1.52 % against a 0.34 % trade cost).

## Ideas
- `032-01.g1.c1_monthly-low-ten-day-rebound` (from F3, F4, F1, F6): In a falling, agitated market, when a coin closes near or below the lowest close of its previous 30 days, it rises over the next 10 days, and the closer the close sits to that prior 30-day low (the further below it, the more so), the larger the rise.
- `032-01.g1.c2_repeated-monthly-lows-exhaustion` (from F5, F2): In a falling, agitated market, the more times a coin has closed below the lowest close of its previous 30 days during the last 10 days, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

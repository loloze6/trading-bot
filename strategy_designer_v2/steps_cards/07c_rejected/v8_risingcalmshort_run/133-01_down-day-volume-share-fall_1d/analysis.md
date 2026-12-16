---
line: 7.c no effect
backtest: 133-01_down-day-volume-share-fall_1d
idea tested: 133-01_down-day-volume-share-fall
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5263 USD
---
## Findings
- **F1:** Inside rising calm the down-day volume share does point the idea's way over several days, but the plan's 1-day horizon is where it is weakest: the Spearman correlation of the 10-day down-volume share with the coin's excess return is -0.045 at 1 day (962 cases, p 0.16), -0.145 at 3 days (318 non-overlapping cases, p 0.010), -0.110 at 5 days (190, p 0.13) and -0.163 at 10 days (93, p 0.12).
- **F2:** At 3 days the short side's unusual move is the same on every grid offset: down-share above half earns +0.87 % (t 1.23, 77 days), +0.79 % (t 0.94, 83 days) and +0.82 % (t 1.19, 85 days) against the coin's drift, compared with +0.23 % (t 0.78, 252 days) at 1 day.
- **F3:** Even so, the short side does not pay, because rising calm drifts up strongly. The coin's mean return there is +0.31 % a day, +1.01 % over 3 days and +3.80 % over 10 days. So the shorts' total move at 3 days is only +0.15 %, +0.01 % and +0.02 % across the offsets (t ≤ 0.21), all below the 0.30 % a trade costs.
- **F4:** The gradient is carried mostly by the up-volume end, not by heavy down volume. Over 3 days, excess return falls from +1.88 % (share 0–0.3, 177 cases) to +0.58 % and +0.57 % (0.3–0.5). It is then -0.94 % (0.5–0.6, 178), -0.47 % (0.6–0.7, 117) and -1.18 % (0.7–1.0, 64), which is not graded inside the short zone. The lowest-share quintile alone shows +0.71 %, +1.86 %, +4.11 % and +10.36 % excess at 1, 3, 5 and 10 days.
- **F5:** The 3-day split holds across coins: heavy-down-share cases trail light ones on all 6 coins with both groups. The gaps are BTC -0.01 % vs +0.76 %, XMR -0.50 % vs +0.95 %, XRP -1.40 % vs +2.29 %, ZEC +0.03 % vs +1.49 %, TRX -1.13 % vs -0.15 % and ADA -4.05 % vs -2.08 %. It also holds in 6 of 7 windows with both groups, the exception being w2.
- **F6:** The plan's standardisation against the share's own past 60 days weakened the signal. Inside rising calm the standardised share correlates less with the coming excess return than the raw share: -0.097 vs -0.145 at 3 days, and -0.022 vs -0.045 at 1 day.
- **F7:** Outside rising calm there is no next-day effect (Spearman +0.020, 5862 cases, p 0.12). Only a weak 10-day one shows there (-0.094, 566 cases, p 0.026), so the pattern is not specific to the brief's regime at short horizons.

## Ideas
- `133-01.c1_down-volume-share-three-day-fall` (from F1, F2, F5, F6): In a rising, calm market, the larger the share of a coin's volume over the past 10 days that traded on its down days, the more its price falls over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

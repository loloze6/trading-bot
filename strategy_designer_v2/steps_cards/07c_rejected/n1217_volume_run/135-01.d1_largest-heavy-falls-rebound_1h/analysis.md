---
line: 7.c no effect
backtest: 135-01.d1_largest-heavy-falls-rebound_1h
idea tested: 135-01.d1_largest-heavy-falls-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4401 USD
---
## Findings
- **F1:** The idea's effect is there in the largest heavy falls, but the plan's cases buried it. The test counted every forecast rise of at least 2 points (7047 cases, +0.18 %, t 0.90). On the explore windows, 48-hour non-overlapping cells with a forecast of 8 to 20 show +1.82 % unusual move (t 2.32, 321 cases over 179 days). Forecasts of 2 to 8 show +0.49 % (t 0.69, 168 cases), and forecasts under 2 show about -0.02 %.
- **F2:** The rebound is graded and lives only at the top of the fall-size-times-volume product. Over 24 hours, deciles 0 to 6 show unusual moves from -0.95 % to +0.49 %, none with t above 0.4 on the positive side. Decile 7 shows +0.42 % (t 0.89), decile 8 +1.51 % (t 2.63, 379 cases, 257 days) and decile 9 +2.38 % (t 2.26, 379 cases, 198 days). The Spearman correlation of the product with the unusual move over all falls is 0.12 (p 2e-14).
- **F3:** Size and volume are both needed. Over 24 hours, large falls on heavy volume rebound +2.01 % (t 2.87, 713 cases). Large falls on light volume show -0.36 % (t -0.60, 172 cases), and small falls on heavy volume -0.34 % (t -0.79, 235 cases).
- **F4:** The rebound comes within the first day and is gone by four days. For the top fifth of the product, the unusual move is +0.94 % over 12h (t 2.92, 1522 cases), +1.95 % over 24h (t 2.94, 758 cases) and +1.81 % over 48h (t 2.54, 372 cases). Over 96h it is +0.31 % (t 0.22, 186 cases), and over 168h +2.04 % (t 0.72, 105 cases).
- **F5:** The top-fifth rebound over 24 hours lives in agitated and unsettled agitation and not in calm markets. It is +4.25 % in agitated markets (t 2.46, 142 cases, 81 days), +2.15 % with agitation unknown (t 3.11, 395 cases), and +0.10 % in calm markets (t 0.18, 221 cases, 143 days).
- **F6:** By trend, the top-fifth rebound over 24 hours is weakest in falling markets. It is +2.89 % in rising markets (t 2.70, 214 cases), +1.76 % in choppy markets (t 2.34, 244 cases) and +0.50 % in falling markets (t 0.98, 219 cases).
- **F7:** The top-fifth 24-hour rebound holds in both halves of the explore period. It is +1.23 % in windows w1 to w12 (t 2.38, 305 cases) and +2.43 % in w13 to w18 (t 2.31, 453 cases).
- **F8:** Its total move, +2.33 % per case over 24 hours, is about 7 times the 0.34 % cost of a trade.
- **F9:** The mirror case shows nothing, so the effect is specific to falls. Large 24-hour rises on heavy volume show no continuation or reversal: the top fifth of rises shows -0.20 % over 24h (t -0.42) and -0.43 % over 48h (t -0.43).

## Ideas
- `135-01.d1.c1_heavy-falls-rebound-next-day` (from F1, F2, F3, F4, F7, F8): A 24-hour fall rebounds over the next day, and the rebound grows faster than in proportion to the fall's size against the coin's usual daily swing over the past 30 days times its 24-hour volume against the coin's average day over the past 30 days. Small or light falls see no rebound, and the largest falls on the heaviest volume carry it.
- `135-01.d1.c2_agitated-heavy-falls-rebound` (from F5, F2, F4, F8): In an agitated market, a 24-hour fall rebounds over the next day, and the rebound grows faster than in proportion to the fall's size against the coin's usual daily swing over the past 30 days times its 24-hour volume against the coin's average day over the past 30 days.
- `135-01.d1.c3_heavy-dips-in-uptrends-rebound` (from F6, F2, F4): In a rising market, a 24-hour fall rebounds over the next day, and the rebound grows faster than in proportion to the fall's size against the coin's usual daily swing over the past 30 days times its 24-hour volume against the coin's average day over the past 30 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

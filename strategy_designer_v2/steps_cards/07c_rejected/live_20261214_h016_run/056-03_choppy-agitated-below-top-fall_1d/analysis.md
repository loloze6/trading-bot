---
line: 7.c no effect
backtest: 056-03_choppy-agitated-below-top-fall_1d
idea tested: 056-03_choppy-agitated-below-top-fall
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3803 USD
---
## Findings
- **F1:** In the choppy agitated regime, coins rose rather than fell: on the non-overlapping grid the mean total move was +3.8 % over 5 days (60 cases), +7.1 % over 10 days (34 cases) and +19.8 % over 20 days (17 cases), and the excess over the coin's drift was +2.5 %, +4.6 % and +14.8 % (t 1.17, 1.23 and 1.41); only 29 % to 47 % of these cases ended down.
- **F2:** The past 10-day return is the one grade with a t above 2: over the next 10 days the excess return rises with the coin's 10-day return (slope +0.21, day-clustered t 2.16, 58 cases on 42 days). The lowest third of past 10-day returns had an excess of -2.6 %, against +1.1 % for the middle third and +5.8 % for the top third.
- **F3:** The depth below the 60-day closing high grades the move in the idea's direction, but only weakly at every horizon from 2 to 10 days (day-clustered t 0.59 to 1.40). At 7 days the deepest third had an excess of -0.06 % against +6.0 % for the shallowest third (78 cases, 57 days, t 1.40). At 5 days it was -1.0 % against +4.1 % (113 cases, 81 days, t 0.65). Step 5's 20-day slope was +0.0041 (t 0.84).
- **F4:** Even the deepest third did not fall on average. At 5 days a short on it earned -0.23 % before costs (38 cases), although 60.5 % of those cases ended down against 39.5 % in the shallowest third. A few large rebounds offset more frequent small falls.
- **F5:** The deep-slip weakness is not stable across coins or years:
- **F6:** The tested short was paid against the coin's drift. The unusual move was -0.42 % per 20 days (t -0.16, 83 days), the drift in the short's direction was -3.60 %, and a trade cost 0.31 %. The book's Sharpe was -0.99, with a yearly return of -56.4 % over 2.84 years.

## Ideas
- `056-03.c1_recent-slide-continues-ten-days` (from F2, F1, F6): In a choppy, agitated market, the lower a coin's return over the past 10 days, the larger its fall over the next 10 days.
- `056-03.c2_below-top-fall-one-week` (from F3, F4, F5): In a choppy, agitated market, the further a coin's close sits below its highest close of the past 60 days, the larger its fall over the next 7 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

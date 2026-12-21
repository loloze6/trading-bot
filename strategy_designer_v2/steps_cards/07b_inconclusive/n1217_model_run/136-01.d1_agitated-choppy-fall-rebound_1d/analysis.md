---
line: 7.b inconclusive
backtest: 136-01.d1_agitated-choppy-fall-rebound_1d
idea tested: 136-01.d1_agitated-choppy-fall-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2451 USD
---
## Findings
- **F1:** The test's result is on the side the idea predicts but short of the bar: the mean excess 2-day return is +0.83 % per case, with a day-clustered t of 1.91 over 380 independent days and 538 cases. The supporting slope on the forecast is 0.00055 and failed its t ≥ 1 check.
- **F2:** In the explore half, down days in choppy agitated markets (139 cases on the 2-day grid) are followed by a 2-day excess of +1.30 % (t 1.30), and nearly all of it sits in the deepest quarter of scaled falls. That quarter gives +4.93 % (t 2.22, 35 cases); the other three quarters give -1.38 %, +0.88 % and +0.69 % (t -0.91 to 0.62). The effect is real only for outsized falls, which is why a linear slope on the forecast stays weak.
- **F3:** Across all choppy markets (calm, agitated and unsettled together), the deepest quarter of scaled falls shows the same rebound: +2.69 % over 2 days (t 2.53, 95 cases), +3.36 % over 3 days and +3.59 % over 5 days (t 2.17). The lower three quarters give -0.48 % to +0.54 %.
- **F4:** The effect is uneven across coins and years.
- **F5:** The rebound does not depend on a close pinned at the low, as the brief claims. Days closing in the low third of their range give +1.51 % (62 cases), the middle third +0.79 % (66), and the top third +3.13 % (11).
- **F6:** The regime is thin. Choppy agitated was only 7 % of the coins' days, and the explore half held cases on only 8 coins, 5 of them with 4 cases or fewer. The data available holds ten more coins with daily bars that the test did not use: ETH, XMR, LINK, UNI, AVAX, SOL, INJ, SUI, TAO and ONDO. More cases are therefore available.

## Ideas
- `136-01.d1.b1_choppy-agitated-rebound-more-coins` (from F1, F2, F4, F6): In a choppy, agitated market, the deeper a coin's one-day fall measured in units of its 20-day swing of daily returns, the larger its rise over the next two days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

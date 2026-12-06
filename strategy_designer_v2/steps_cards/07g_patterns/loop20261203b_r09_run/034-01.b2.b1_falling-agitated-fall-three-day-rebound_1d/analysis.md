---
line: 7.g patterns
backtest: 034-01.b2.b1_falling-agitated-fall-three-day-rebound_1d
idea tested: 034-01.b2.b1_falling-agitated-fall-three-day-rebound
step 5: confirmed
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5385 USD
---
## Findings
- **F1:** In falling agitated bars, on down days only, a wider day's high-low range (in units of the coin's 30-day daily swing) is followed by a larger 3-day return above the coin's drift: slope +0.083, t 3.10 (day-clustered), 51 cases on 33 days. This is the only one of about 30 slopes I looked at that stands out, so it sits near the bar for many looks.
- **F2:** The effect is limited to down days in falling agitated bars. On up days in the same regime the range slope is −0.006 (t −0.48, 76 cases). Outside falling agitated bars, all days, it is +0.003 (t 0.95, 1315 cases).
- **F3:** Graded in terciles of range on falling agitated down days, the 3-day excess return is −2.48 % in the narrowest third (13 cases), −0.03 % in the middle (23) and +4.69 % in the widest (15).
- **F4:** The same sign holds at other horizons on falling agitated down days, but weakly: 1 day slope +0.008 (t 0.99, 169 cases, 95 days); 5 days slope +0.041 (t 1.37, 44 cases, 23 days). Volume against its 20-day median points the same way at 3 days (slope +0.092, t 1.76, 51 cases).
- **F5:** On these four coins in the explore half, the depth of the fall itself does not predict the 3-day excess return. The tested forecast's input, the day's return over its 30-day swing, has a slope of −0.005 (t −0.48, 127 cases, 61 days). Across its quintiles the excess return runs +3.55 %, −2.20 %, +1.75 %, +2.21 %, +1.30 %, with no grading.
- **F6:** The width of the day, not its depth, carries the rebound across most coins. The widest-range tercile of falling agitated grid cases (all days) has a 3-day excess of +3.26 % on BCH, +5.31 % on LTC and +3.84 % on XMR, but −0.06 % on BTC.
- **F7:** The weekday pattern does not stand out. Friday's next-day excess in falling agitated days is +1.00 % (t 2.56, 32 days, day-clustered), but this is one of seven weekdays and it is not graded, so I write no idea from it.

## Ideas
- `034-01.b2.b1.g1_wide-down-day-rebound` (from F1, F2, F3, F4, F5, F6): In a falling, agitated market, the wider a down day's high-to-low range measured against the coin's 30-day daily swing, the larger the coin's rise over the next three days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

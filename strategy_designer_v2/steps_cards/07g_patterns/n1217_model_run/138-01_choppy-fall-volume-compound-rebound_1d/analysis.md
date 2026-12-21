---
line: 7.g patterns
backtest: 138-01_choppy-fall-volume-compound-rebound_1d
idea tested: 138-01_choppy-fall-volume-compound-rebound
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4470 USD
---
## Findings
- **F1:** Choppy days do not carry the rebound evenly; it sits in the agitated half. On choppy agitated down days, the slope of the next 2-day excess return on the day's fall in 20-day swings is +3.51 % per swing (t 2.61, 151 cases). In choppy calm it is +1.30 % (t 1.58, 174 cases) and in choppy with the agitation unsettled +0.95 % (t 0.83, 149 cases).
- **F2:** Choppy agitated down days larger than one 20-day swing are followed by a 2-day excess return of +5.62 % (t 2.79, 34 cases). Smaller choppy agitated falls give -0.11 % (t -0.11, 117 cases), and big falls in choppy calm give +1.51 % (t 1.35, 38 cases).
- **F3:** The choppy agitated fall-to-rebound slope is positive in every year it can be read:
- **F4:** The book in choppy days earns most in the agitated half: +18.2 bps a day (t 2.98, 738 days), against +14.3 bps in calm (t 2.30, 896 days) and +16.7 bps with the agitation unsettled (t 2.07, 730 days).
- **F5:** In choppy down days, volume acts as a floor, not a multiplier. The largest third of falls rebounds as follows over 2 days:
- **F6:** The 2-day rebound does not hold at 4 days in choppy agitated (slope -2.06 %, t -0.64, 76 cases), so the move is short-lived. Other angles stood out from nothing given how many were read:

## Ideas
- `138-01.g1_agitated-chop-volume-fall-rebound` (from F1, F2, F3, F4, F5, F6): In a choppy, agitated market, after a down day, the rise over the next two days grows with the day's fall measured in its 20-day swing multiplied by the day's volume against its 20-day average volume.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

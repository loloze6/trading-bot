---
line: 7.g patterns
backtest: 133-03.g1.b1.d3_deep-agitated-choppy-rebound_1d
idea tested: 133-03.g1.b1.d3_deep-agitated-choppy-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4424 USD
---
## Findings
- **F1:** Across all 12 coins and every regime, a day that fell more than one usual daily move (the return divided by the 60-day standard deviation, under -1) is followed by a next-day return above the coin's drift that grows with the fall's depth: +0.75 % for -1 to -1.5 (382 cases, 234 days, t by day 1.68), +0.92 % for -1.5 to -2 (188 cases, 113 days, t 1.65), and +1.58 % below -2 (129 cases, 64 days, t 1.68). This is positive in 13 of 18 windows. Days with a scaled move between -1 and +1 show nothing (t 0.73 and -1.55).
- **F2:** That rebound is largest when the coin's trend is choppy: +1.90 % per case (180 cases, 120 days, t by day 2.68). It is +0.76 % in falling (t 1.52) and +0.52 % in rising (t 1.01). The tested regime, choppy agitated, held only 21 of the deep falls under -1.5 (+2.90 %, t 1.44), so the effect is in choppy markets as a whole, calm ones included (choppy calm, falls under -1.5: +1.74 %, 45 cases, t 2.32).
- **F3:** The choppy rebound is a one-day effect. Over 3 days on the non-overlapping grid it is +1.94 % with t 1.26 (56 cases, 41 days), about the same move as the first day alone. Its one-day size of about +1.9 % above drift is roughly 7 times the 0.28 % cost of a trade, while the tested idea's measured unusual move is +0.20 %.
- **F4:** In a falling trend, an up day of more than one usual move is followed by a next-day return below the coin's drift: -0.96 % (216 cases, 134 days, t by day -2.57). In choppy trends the same is -0.16 % (t -0.41), and in rising trends it is +0.62 % (t 1.64). Big up days alone, round 1, were negative in every falling sub-regime: agitated -1.52 % (t -2.07, 19 cases), calm -1.05 % (t -1.91, 77), and unknown agitation -3.96 % (t -3.64, 10).
- **F5:** The brief's own bet goes the wrong way. Betting the last day's direction times the sign of the 60-day fitted lag-1 coefficient loses where the coefficient is mildly positive (0.05 to 0.2): -0.87 % on down days (395 cases, 304 days, t by day -2.26) and -0.45 % on up days (t -1.71). It is not reliably positive where the coefficient is strongly negative (t by day 1.13 and 1.33).
- **F6:** Inside falls under -1, the rebound is larger when the fitted coefficient is positive: +1.40 % (181 cases, 114 days, t by day 2.02), against +0.60 % when it is negative (435 cases, 225 days, t 1.79). The rebound after a deep fall is a reversal of the fall whatever the fitted coefficient says, contrary to the theory that a positive coefficient predicts continuation.
- **F7:** Other angles do not stand out enough among the many looked at:

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-03.g1.b1.d3.g1_choppy-scaled-fall-next-day-rebound` (from F1, F2, F3, F6): In a choppy market, a down day is followed by a rise over the next day that grows with the size of the day's fall measured in the coin's usual daily move over the past 60 days.
- `133-03.g1.b1.d3.g2_falling-market-up-day-fade` (from F4): In a falling market, an up day is followed by a fall over the next day that grows with the size of the day's rise measured in the coin's usual daily move over the past 60 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

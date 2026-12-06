---
line: 7.b inconclusive
backtest: 103-02.b1.d3_convex-sharp-fall-rebound_1d
idea tested: 103-02.b1.d3_convex-sharp-fall-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2269 USD
---
## Findings
- **F1:** The tested result points the way the idea predicts but falls just short of the bar. The top-third mean excess next-day return is +1.08 % with a day-clustered t of 1.95 (196 cases on 167 days). Top minus bottom is +1.21 %, which passes. The idea's size is +0.45 % unusual move per case (t 1.48, 420 days, strength 0.100).
- **F2:** The effect sits almost entirely in the deepest fifth of scaled falls rather than growing smoothly with the fall. In choppy agitated down days, the next-day excess is +0.61 %, +0.55 %, −0.63 % and +0.14 % for quintiles q1 to q4 (all |t| < 0.9, about 46 cases each), then +2.39 % for q5 (t 1.98, 47 cases, hit rate 62 %). The Spearman correlation between scaled fall and next-day excess is only 0.07, which is why a forecast spread across all down days blurs it.
- **F3:** In the deepest quintile the rebound keeps building past the test's 1-day horizon. Excess over drift in q5 is +2.39 % at 1 day (t 1.98), +3.21 % at 2 days (t 2.43) and +4.01 % at 3 days (t 2.87, 46 cases, hit rate 67 %). Quintiles q1 to q4 stay near zero at 2 and 3 days (|t| ≤ 1.08).
- **F4:** The rebound after the deepest 40 % of falls is positive on every coin and in every year of the explore half, but no single group has enough cases to stand alone. By coin, means range from +0.78 % (LTC, 28 cases) to +2.71 % (XMR, 14 cases, t 2.18). By year they range from +0.38 % (2021, 34 cases) to +1.84 % (2020, 40 cases). The explore half holds only 5 coins (ETH, LTC, XMR, XRP, ZEC) and 92 such cases.
- **F5:** Within the deepest 40 % of falls, a close near the day's low carries more of the rebound, as the brief's source said. Closes in the bottom quarter of the day's range show +1.72 % (58 cases, t 1.77, hit rate 66 %) against +0.55 % for other closes (34 cases, t 0.57).
- **F6:** The rebound after deep scaled falls is not exclusive to choppy agitated markets. Above the same fall threshold, choppy agitated gives +1.29 % (92 cases, t 1.80) and falling agitated gives +2.24 % (39 cases, t 2.89). Calm and rising regimes give +0.10 % to +0.67 % (t ≤ 1.03). Agitation appears to matter more than the absence of trend.
- **F7:** Ordinary days show nothing. Choppy agitated up days are followed by +0.02 % excess (350 cases, t 0.05). Each trade costs 0.30 %, against a per-case total move of +0.63 % across all down days but +2.39 % above drift in the deepest quintile.

## Ideas
- `103-02.b1.d3.b1_convex-fall-rebound-more-coins` (from F1, F4): In a choppy, agitated market, on a day a coin falls, the next day's rise grows more than in proportion to the fall measured against the coin's own usual daily swing over the past 90 days, so that the deepest scaled falls carry most of the rebound.
- `103-02.b1.d3.b2_deep-fall-three-day-rebound` (from F2, F3, F7): In a choppy, agitated market, on a day a coin falls, its rise over the next three days grows more than in proportion to the fall measured against the coin's own usual daily swing over the past 90 days, so that the deepest scaled falls carry most of the rebound.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

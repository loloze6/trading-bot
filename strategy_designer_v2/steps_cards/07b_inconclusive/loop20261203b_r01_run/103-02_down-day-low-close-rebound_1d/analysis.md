---
line: 7.b inconclusive
backtest: 103-02_down-day-low-close-rebound_1d
idea tested: 103-02_down-day-low-close-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3967 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but is short of the bar: the close-location slope has t 1.16 (1058 cases, 698 days) and the top third of the forecast earns +0.84 %. In the explore half, the slope of the next-day excess return on close location (down days, choppy agitated) is 0.027 with t 1.11 (269 cases, 196 days), and the Spearman correlation is only 0.023.
- **F2:** The rise is graded by the size of the fall scaled by the coin's own 90-day daily swing, not by where the close sits: on the same 269 down days the slope on the scaled fall has t 2.58 (2.17 with a 30-day swing). Fitting both together gives 0.018 per unit of scaled fall and only 0.005 for close location.
- **F3:** The rebound sits in the deepest falls. The deepest quartile of scaled falls earns +3.3 % excess the next day (t 2.67, 81 cases, 61 days) against +0.04 % to +0.86 % (t 0.05 to 1.22) for the other three quartiles. By sextile it is +2.1 % and +1.6 % for the two deepest against −0.1 %, −0.9 %, +0.9 % and +0.9 % for the rest.
- **F4:** The deep-fall rebound is broad. The deepest third of scaled falls has a positive mean next-day excess on all 6 coins (+1.2 % to +3.1 %) and in every year 2017 to 2021 (+1.0 % to +4.9 %).
- **F5:** The effect belongs to the brief's regime. Outside choppy agitated markets the deepest quartile of scaled falls earns only +0.53 % (t 1.50, 736 cases) and the scaled-fall slope has t 1.75. Inside the regime, up days earn −0.10 % (t −0.24) against +1.21 % on down days (t 2.29).
- **F6:** One day is the right horizon. On non-overlapping grids, the scaled-fall slope drops to t 0.33 over 2 days (116 cases) and t 1.30 over 3 days (81 cases).
- **F7:** The deep-fall cases move about +3.3 % excess per case. That is about 12 times the 0.27 % cost of a trade, against a total move of only 0.56 % per case (2.1 times the cost) for the tested close-location idea.

## Ideas
- `103-02.b1_scaled-sharp-fall-rebound` (from F2, F3, F4, F5, F6, F7): In a choppy, agitated market, on a day a coin falls, the larger that fall measured against the coin's own usual daily swing over the past 90 days, the larger its rise over the next day.
- `103-02.b2_low-close-rebound-more-coins` (from F1): In a choppy, agitated market, on a day a coin falls, the nearer its close sits to the day's low within the day's range, the larger its rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

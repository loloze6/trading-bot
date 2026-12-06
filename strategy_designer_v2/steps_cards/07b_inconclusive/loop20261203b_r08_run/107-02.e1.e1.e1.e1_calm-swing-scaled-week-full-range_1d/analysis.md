---
line: 7.b inconclusive
backtest: 107-02.e1.e1.e1.e1_calm-swing-scaled-week-full-range_1d
idea tested: 107-02.e1.e1.e1.e1_calm-swing-scaled-week-full-range
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3617 USD
---
## Findings
- **F1:** Step 5's slope came out on the side the idea predicts but short of the bar (t 1.03 on 248 rising-calm grid cases). In the explore half the same slope had t 1.96 at 10 days on only 60 cases. The rising calm regime holds 11 % of the coins' days, so the 12-coin list (5 of whose coins have no data here) yields few independent cases.
- **F2:** The unclipped week's move, in units of the coin's own swing, predicts the 10-day excess return more strongly than the clipped forecast on the same 60 cases. The swing-scaled move has slope t 3.10 (correlation 0.38). The same move scaled by a 20-day swing has t 4.23 (corr 0.53), against t 1.96 (corr 0.25) for the forecast. The extremes of the gradient run the way the idea says, with a dip in the middle: the swing-scaled quartiles' excess returns are -11.0 %, +1.1 %, +0.1 % and +5.0 %, and the raw-move quintiles' are -9.2 % at the bottom and +14.9 % at the top. A long-only forecast clipped at 0 removes the falling half, where much of the spread lies (the 30 falling weeks average -4.9 % against +2.5 % for the 30 rising ones).
- **F3:** The effect is not spread evenly. It sits mainly in XRP (scaled-move t 3.87, corr 0.79, 11 cases) and in window w11/2019 (t 2.71, 11 cases), with ETH at t 0.58 on 31 cases and w14 and w18 near 0 (t 0.17 and 0.50). On so few cases per coin and per period, it cannot yet be said to belong to one coin or one period.
- **F4:** The 10-day horizon is where the forecast shows best in the explore half. Its slope t is 1.51 at 5 days, 1.96 at 10 days and -0.10 at 20 days, so the plan's horizon is not the cause of the unclear result.
- **F5:** Measured as the workflow measures, the size is not yet positive. The unusual move is -1.94 % per case (t -1.77, 172 days, 234 cases) and the total move is -0.50 %, against a 0.31 % cost per trade. Step 5's supporting check, rising weeks against falling or flat ones, gave Welch t -0.05 over all windows, against +2.5 % vs -4.9 % in the explore half. The idea's sign is therefore not yet stable across halves on this coin set.
- **F6:** The brief's steadiness reading (share of up days over 20 days) adds nothing beyond the size of the past rise. In a joint fit on 47 cases its t is 0.16, against 0.87 for the 20-day return. Steadiness is not where the remaining signal lies; the swing-scaled size of the week is.

## Ideas
- `107-02.e1.e1.e1.e1.b1_swing-scaled-week-all-coins` (from F1, F2, F3, F4, F5): In a rising, calm market, the larger a coin's move over the last 5 days measured in units of its own usual daily swing over the past two months, the more it rises over the next 10 days. This runs from its weakest weeks, falls included, which are followed by the smallest rise, to its strongest weeks.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

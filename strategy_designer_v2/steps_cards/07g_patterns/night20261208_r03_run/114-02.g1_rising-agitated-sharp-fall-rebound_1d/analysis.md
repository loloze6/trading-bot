---
line: 7.g patterns
backtest: 114-02.g1_rising-agitated-sharp-fall-rebound_1d
idea tested: 114-02.g1_rising-agitated-sharp-fall-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4415 USD
---
## Findings
- **F1:** Across all regimes, a down day on heavy volume is followed by a rise. Among down days, the top fifth by volume (log volume against its past 60-day median) has a mean next-day excess return of +1.20 % (t 3.04, 409 cases, 254 days). The middle three fifths sit between +0.08 % and +0.27 % (t 0.2 to 0.9), and the lowest fifth is at −0.50 % (t −1.81). The +1.20 % is about 3.5 times the 0.34 % cost of a trade.
- **F2:** The heavy-volume rebound is stable over time. It is +1.19 % (t 2.25, 172 cases) in windows w1 to w12 and +1.21 % (t 2.14, 237 cases) in w13 to w18. It is positive on 6 of 7 coins: ETH +1.43 % (t 2.31), XMR +1.18 % (t 2.48), ADA +1.92 % (t 2.00), BCH +0.92 % (t 1.67). ATOM is the exception at −0.45 % on 30 cases.
- **F3:** The rebound is graded by the depth of the fall. On heavy-volume down days, the deepest third of falls (in 20-day swings) gives +1.58 % (t 2.86) and the middle third +1.53 % (t 2.67), while the shallowest third gives −0.66 % (t −1.04). Across all down days, the product of fall depth and excess volume has a Spearman correlation of 0.137 with the next-day excess return (903 cases).
- **F4:** The rebound is graded by where the day closes in its range. On heavy-volume down days, a close in the lowest third of the range gives +1.60 % (t 2.91, 228 cases), the middle third +1.10 % (t 2.20, 146 cases), and the top third −0.94 % (t −0.75, 35 cases).
- **F5:** On up days, volume says nothing about the next day. All five volume fifths give next-day excess returns between −0.48 % and −0.03 %, with no t beyond ±1.8. The effect belongs to selling on heavy volume, not to heavy volume as such.
- **F6:** The tested situation is weak in its own regime. In rising agitated, falls of 1 to 2 swings give +1.11 % (t 1.67, 113 cases) and the regime as a whole gives +0.08 % (t 0.28). Heavy-volume down days in rising agitated give only +0.49 % (t 0.48, 69 cases), so the rebound does not live in that regime. The bins of the other regimes are just as indistinct, with t under 2.4 on small counts.
- **F7:** The brief's own theme is not supported in these bars:

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `114-02.g1.g1_heavy-volume-fall-rebound` (from F1, F2, F3, F5): The larger a coin's one-day fall measured in its typical daily swing over the past 20 days, and the heavier that day's volume against its usual volume over the past 60 days, the more its price rises over the next day.
- `114-02.g1.g2_heavy-volume-low-close-rebound` (from F1, F4, F5): The lower a coin closes within its daily range on a down day, and the heavier that day's volume against its usual volume over the past 60 days, the more its price rises over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

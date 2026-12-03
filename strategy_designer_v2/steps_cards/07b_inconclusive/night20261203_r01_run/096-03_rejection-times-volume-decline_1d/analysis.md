---
line: 7.b inconclusive
backtest: 096-03_rejection-times-volume-decline_1d
idea tested: 096-03_rejection-times-volume-decline
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3956 USD
---
## Findings
- **F1:** In rising agitated markets, the days that make a new 20-day high are followed by a rise, not a fall. Their unusual move is +2.53 % over 3 days (210 days, t 2.97), +3.12 % over 5 days (207, t 3.02) and +6.60 % over 10 days (202, t 3.61). The other days of the same regime show −0.35 % over 3 days (1,171, t −1.16). These t's are read on every new-high day, so they overlap and overstate certainty. Step 5's own grid cases agree in sign: their drift-adjusted fall is −1.02 % per case (t −1.15, 117 days), which is why its supporting check failed.
- **F2:** Step 5's slope of −0.0032 (t −1.52) does not come from cases that fall. The 3-day unusual move rises across the terciles of the shadow-times-volume product: low +0.75 %, mid +3.27 %, high +3.54 % (72 days each). The Spearman correlation between the product and the 3-day move is +0.04. A larger product goes with a larger rise, not a larger fall.
- **F3:** Neither the rejection nor the volume grades a decline. New-high days in the lowest third of close-in-range rise +2.48 % over 3 days, and those closing near their high rise +1.99 %. The highest third of volume rises +2.17 % over 3 days, against +1.73 % for the lowest third. The Spearman correlation of the 3-day move is −0.05 with close position, −0.05 with volume and +0.07 with shadow length.
- **F4:** No part of the data shows the fall. The mean 3-day unusual move after a new high in this regime is positive on every coin: BTC +2.31 % (99), ETH +0.30 % (44), XMR +2.16 % (33), XRP +12.5 % (12), ZEC +3.16 % (22). It is positive in 7 of 9 windows; the two negative windows, w13 (−8.7 %) and w17 (−2.8 %), hold 4 days each.
- **F5:** The short book loses on the days of its regime: Sharpe −0.49, 0.80 below holding, and a yearly return of −5.3 % over 4.4 years. The total move per case runs 1.46 % against the short, which is 5.1 times the 0.29 % cost of a trade.

## Ideas
- No ideas: The theme's effect is not in the data: in rising agitated markets, new-high days, rejected ones included, are followed by rises on every coin and in every tercile of shadow times volume (F1–F4). No condition, side or horizon on the theme's short side shows a fall, and the regime's full daily history on these coins was already used.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

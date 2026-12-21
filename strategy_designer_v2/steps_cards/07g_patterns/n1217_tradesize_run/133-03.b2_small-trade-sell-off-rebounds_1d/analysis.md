---
line: 7.g patterns
backtest: 133-03.b2_small-trade-sell-off-rebounds_1d
idea tested: 133-03.b2_small-trade-sell-off-rebounds
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3820 USD
---
## Findings
- **F1:** On falling days (grid cases with a negative move z), the 2-day unusual move rises with the trade count against its 30-day norm. The top count quartile gives +2.15 % (t 2.68, 360 cases, 196 days), against +0.43 %, -0.90 % and +0.66 % for the three lower quartiles.
- **F2:** Volume against its 30-day norm gives the same pattern among falling days, slightly stronger. The top volume quartile gives +2.40 % over 2 days (t 2.94, 360 cases, 195 days), while the other three quartiles sit between -0.44 % and +0.30 % (all |t| < 0.75).
- **F3:** The average trade size adds nothing to the rebound. Across the four size quartiles of falling days the 2-day unusual move is +1.39 %, +0.23 %, +0.29 % and +0.44 % (all t < 0.9). In the count-by-size table the high-count row is positive in every size column (+3.82 %, +1.06 %, +3.10 %, +0.94 %).
- **F4:** Inside the tested signal the effect is graded. By forecast quartile the 2-day unusual move goes -0.43 %, +1.19 %, +1.90 % to +3.98 % (top quartile t 2.73, 66 cases, 52 days). The deepest-fall quartiles of the signal carry it: +2.51 % (t 1.96) and +3.78 % (t 2.22), against +0.82 % and -0.45 % for the shallowest.
- **F5:** Among large falls (z < -1), the days the tested signal fires rebound +3.01 % over 2 days (t 2.19, 93 cases, 52 days). Large falls without the signal rebound +0.72 % (t 0.88, 235 cases). The difference comes from the count/volume burst that the signal requires.
- **F6:** Most other angles show nothing that stands out from chance given how many were looked at. These include the 2-day unusual move by move decile (one cell at t -2.03 among ten), weekday (all |t| < 1.1), close location within the day's range and day range terciles (t < 1.7), rises by trade size or count (|t| < 1.9), and regime cells of large falls (best: choppy agitated +6.06 %, t 2.02, only 16 cases).
- **F7:** The book loses to holding even though each case is large: Sharpe 0.59 against holding by -0.08, Calmar 0.25. Per case the total move (+1.16 %) is 3.4 times the 0.34 % cost. The cost is not the obstacle; what holds the book back is the size gate, which dilutes and narrows the cases (F3) and keeps the book in a position only 19 % of days.

## Ideas
- `133-03.b2.g1_trade-count-burst-fall-rebound` (from F1, F3, F4, F5): A coin's one-day fall made on a day when its number of trades jumps above its own 30-day norm is partly given back over the next 2 days, whatever the average trade size does. The deeper the fall and the larger the jump in trade count, the larger the rebound.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-03.b2.g2_heavy-volume-fall-rebound` (from F2, F3, F5): A coin's one-day fall made on volume well above its own 30-day norm is partly given back over the next 2 days. The deeper the fall and the more the day's volume exceeds its norm, the larger the rebound.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

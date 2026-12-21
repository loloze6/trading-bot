---
line: 7.g patterns
backtest: 133-01.c1.g2.b1.b2_heavy-deep-breakout-continuation_4h
idea tested: 133-01.c1.g2.b1.b2_heavy-deep-breakout-continuation
step 5: confirmed
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.6740 USD
---
## Findings
- **F1:** In a calm market, a 4h close below the prior 24-hour low on volume above the prior five days' mean keeps falling. The unusual move is −64.8 bp over 12 hours (t −3.32, 1092 cases on 471 days), about twice the 0.31 % cost of a trade; on the same bars in an agitated market it is +12.4 bp (t 0.39, 976 cases).
- **F2:** That calm heavy breakdown is graded. By volume quartile, lightest to heaviest, the 12-hour unusual move is −12.9, −72.9, −68.3 and −104.4 bp (top quartile t −3.96). By depth quartile it is −31.2, −55.4, −66.5 and −106.1 bp (top quartile t −2.82). The slope of strength on log volume ratio is −0.106.
- **F3:** The calm heavy breakdown is negative on 7 of 9 coins (BTC −42 bp t −2.30, LTC −51 t −1.99, XRP −62 t −2.13, ZEC −66 t −2.19, BCH −94 t −2.85, ADA −210 t −3.67, DOGE −186 t −2.55). By year it is negative from 2018 to 2021 (−93, −12, −81, −106 bp) and positive only in 2016 and 2017 (+13 and +27 bp, on 82 and 15 cases). It holds in each calm trend: falling calm −50.7 bp (t −2.36), rising calm −94.4 bp (t −3.15), choppy calm −62.3 bp (t −1.72).
- **F4:** The tested heavy breakout's gain comes from bars opening 04:00 to 12:00 UTC. Those cases earn +99.3 bp over 12 hours (t 3.56, 1858 cases on 810 days), against −8.7 bp (t −0.63, 1814 cases) for bars opening 16:00 to 00:00. The day-session gain is positive in every year 2016 to 2021 (+46 to +142 bp); the other session's sign flips from year to year (−59 to +95 bp).
- **F5:** Hour alone does not carry this. On the unconditional 3-bar grid, hour 0 gives +3.8 bp (t 0.41) and hour 12 gives +0.5 bp (t 0.05), while heavy breakouts at hour 12 give +114 bp (t 3.06), at hour 8 +76 bp (t 2.60) and at hour 0 −17.6 bp (t −0.71).
- **F6:** Breakouts on volume below the five-day mean drift back. Their move is −20.9 bp over 4 hours (t −3.49) and −41.1 bp over 24 hours (t −2.22, 2152 cases), negative in 5 of 6 years. The reversal is not graded by volume: by quartile it is −62, +10, −69 and −44 bp. It is a weak lean, not a graded effect.
- **F7:** The brief's own situation shows no reversal. A bar that pierces the 24-hour high and closes back inside gives +2.8 bp over 12 hours (t 0.33, 5967 cases). A bar that pierces the low and closes back inside gives −17.2 bp (t −1.61, 5629 cases), the sweep's own direction.

## Ideas
- `133-01.c1.g2.b1.b2.g1_calm-heavy-breakdown-continuation` (from F1, F2, F3): In a calm market, when a 4-hour bar closes below the lowest low of the coin's previous 24 hours, the price keeps falling over the next 12 hours. The fall is larger the heavier the bar's volume against the coin's bars of the previous five days and the further the close sits below that low.
- `133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout` (from F4, F5): When a 4-hour bar opening between 04:00 and 12:00 UTC closes above the highest high of the coin's previous 24 hours on volume heavier than its bars of the previous five days, the price keeps rising over the next 12 hours. The rise is larger the heavier that volume and the further the close sits above that high.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 133-01.c1.g2_heavy-volume-high-break-continues_4h
idea tested: 133-01.c1.g2_heavy-volume-high-break-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4901 USD
---
## Findings
- **F1:** Breakouts that close above the prior 24-hour high are graded by volume, as the tested idea says, but almost all of the gain sits in the heaviest quarter. Measured over 3 bars against the coin's typical 30-bar volume, the unusual move runs from the lightest to the heaviest volume quarter as -0.43 % (t -2.60), -0.09 % (t -0.48), +0.24 % (t 1.20) and +1.50 % (t 2.77), with about 620 to 680 cases per quarter on 415 to 446 days.
- **F2:** The breakout's depth matters even more sharply, though only at the extreme. Depth is the close's distance above the prior 6-bar high in units of the coin's mean 30-bar range. In the deepest quarter the unusual move is +1.51 % over 3 bars (t 2.96, 716 cases, 424 days) and the total move +1.68 %, about 5 times the 0.31 % cost of a trade. The other three quarters give -0.10 %, -0.18 % and -0.07 %, with t between -1.10 and -0.33.
- **F3:** The brief's own situation, a bar that pierces the prior 24-hour extreme and closes back inside, shows no reversal. After a sweep of the high the unusual move is -0.07 % (t -0.58, 2401 cases, 1057 days). After a sweep of the low it is -0.03 % (t -0.21, 2139 cases, 887 days). Over 6 bars there is no lean either.
- **F4:** Among sweeps of the high, the grading runs opposite to the brief. Reclaim is the distance the close sits back under the pierced high, in units of the coin's mean range. When the close stays just under the high (smallest reclaim quarter) the coin falls: -0.49 % (t -2.86, 601 cases, 454 days). The deepest reclaim quarter rises: +0.31 % (t 1.27). The middle quarters are -0.03 % and -0.07 %.
- **F5:** Pierce depth does not grade the reversal on either side. For sweeps of the high, the pierce quarters run from +0.00 % to -0.18 %, every |t| under 1. For sweeps of the low they run -0.34 % to +0.20 %, every |t| under 1.9.
- **F6:** The breakdown mirror of F1 is weaker. Closes below the prior 24-hour low on the heaviest volume quarter fall -0.57 % (t -2.02, 561 cases, 268 days). The deepest breakdown quarter gives -0.41 % (t -1.29). With about 100 cells looked at, this does not stand out clearly.
- **F7:** Other angles show nothing that stands out once the number of cells examined is counted. The regimes (all |t| under 1.7 for the whole book's bars) and weekdays (Friday +0.26 %, t 1.62) are flat. One hour stands out alone: 20:00 UTC at -0.42 %, t -2.27, on only 424 cases.

## Ideas
- `133-01.c1.g2.g3_pinned-failed-high-break-fades` (from F4, F3): When a 4-hour bar trades above the highest high of the coin's previous 24 hours and then closes back just under it, the price falls over the next 12 hours. The fall is larger the closer the close stays to that high, measured against the coin's typical 4-hour range.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-01.c1.g2.g1_deep-close-above-day-high` (from F2, F1): When a 4-hour bar closes above the highest high of the coin's previous 24 hours, the price keeps rising over the next 12 hours. The rise is larger the farther the close sits above that high, measured against the coin's typical 4-hour range over the previous five days.
- `133-01.c1.g2.g2_deep-heavy-high-break-continues` (from F1, F2): When a 4-hour bar closes above the highest high of the coin's previous 24 hours on volume far above its bars of the previous five days, the price keeps rising over the next 12 hours. The rise grows with the product of how far the close sits above that high (against the coin's typical 4-hour range) and how heavy the volume is.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

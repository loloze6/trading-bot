---
line: 7.c no effect
backtest: 133-01.c1_heavy-volume-upper-sweep-continues_4h
idea tested: 133-01.c1_heavy-volume-upper-sweep-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4573 USD
---
## Findings
- **F1:** The tested continuation is not there: across all regimes, 4h upper sweeps (high above the prior 6-bar high, close back below it) were followed by a mean excess of -0.052 % over 12 hours (t -0.43, 2548 cases on 1111 days), and by -0.330 % over 24 hours (t -1.39, 1334 cases).
- **F2:** In a falling market the market did the opposite of the tested idea, as the brief's own theory says: upper sweeps were followed by -0.321 % excess over 12 hours (t -2.15, 659 cases on 377 days) and -0.536 % over 24 hours (t -1.71, 354 cases). Upper breaks that closed beyond the high in the same market rose +0.223 % (t 1.06), so a close back inside does behave differently from a close beyond.
- **F3:** The fall after a falling-market upper sweep is graded, but against the brief's grading. Sweeps with the shallowest poke (in units of the coin's usual 4h range) fell -0.576 % over 12 hours (t -2.66, 220 cases), against -0.054 % (t -0.22) for the deepest. Sweeps that closed only just under the prior high fell -0.546 % (t -2.86), against -0.332 % (t -1.22) for those closing furthest back. Neither link is monotonic: the Spearman correlations are only +0.049 for depth and +0.042 for close-back.
- **F4:** Over all regimes, upper sweeps whose close sat closest under the swept high (lowest close-back quartile, in range units) fell -0.488 % over 12 hours (t -2.90, 616 cases on 454 days). The quartile that closed furthest back rose +0.134 % (t 0.51). The lower-sweep mirror leans the same way but weakly: -0.247 % (t -1.22) for the nearest closes against +0.107 % for the furthest.
- **F5:** Volume does not grade the upper sweep's move as the tested idea needs. Over 12 hours the volume quartiles gave -0.065 %, -0.257 %, -0.359 % (t -1.96) and +0.297 % (t 1.24). In a falling market the volume terciles gave -0.183 %, -0.692 % and -0.092 %.
- **F6:** The falling-market fade is concentrated in the earlier part of the data. In windows w1–w9 it was -0.864 % (t -2.57, 180 cases); in w10–w18 it was -0.117 % (t -0.74, 479 cases). Of the years, 2018 carried -0.955 % (t -2.82), and 2020 had the opposite sign at +0.222 %.
- **F7:** The lower-sweep mirror in a falling market rose, but without proof: +0.261 % over 12 hours (t 1.31, 593 cases) and +0.429 % over 24 hours (t 1.01). Even the strongest per-case move (about 0.3–0.5 %) only just reaches the 0.31 % cost of a trade.

## Ideas
- `133-01.c1.c1_falling-market-shallow-sweep-fades` (from F2, F3, F6): In a falling market, when a 4-hour bar's high goes above the highest high of the coin's previous 24 hours and the bar then closes back below that high, the price falls over the next 12 hours. The fall is larger the smaller the bar's poke above that high, against the coin's usual 4-hour range over the previous five days.
- `133-01.c1.c2_near-close-upper-sweep-fades` (from F1, F4, F5): When a 4-hour bar's high goes above the highest high of the coin's previous 24 hours and the bar then closes back below that high, the price falls over the next 12 hours. The fall is larger the closer the bar's close sits under that high, against the coin's usual 4-hour range over the previous five days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

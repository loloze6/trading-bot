---
line: 7.g patterns
backtest: 099-01.b1_high-close-fade-more-coins_1d
idea tested: 099-01.b1_high-close-fade-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4118 USD
---
## Findings
- **F1:** The tested effect does not survive a change of grid. On the offset-0 two-day grid in rising calm (458 cases on 268 days), the 2-day return falls as the close moves toward the day's high: −3.62 % per unit of close location, day-clustered t −2.73. Close-location quintiles run from +1.70 % down to −0.64 % (q5 minus q1 Welch t −2.52). On the offset-1 grid the same regression gives a positive slope, +1.33 % per unit, t +1.22.
- **F2:** The next-day return shows no order across close location on every rising-calm bar (about 185 bars per quintile). The quintile means are +0.37 %, +0.79 %, +0.14 %, +0.19 % and +0.28 %, so even the shortest horizon carries no graded fade.
- **F3:** Rising calm carries a strong upward drift against any short. Its mean 2-day return on the grid is +0.62 %, against +0.51 % over all bars, and the per-coin means are positive for 4 of 5 coins (BTC +0.74 %, ETH +0.67 %, XMR +0.15 %, ZEC +2.68 %, ADA −1.14 %). The book lost −25.1 bps per active day over 951 coin-days.
- **F4:** The pattern that is steadiest across the two grids is a long one, not a short one. Days of heavy volume relative to their 20-day average are followed by larger 2-day rises. Volume quintile q5 averages +2.35 % against −0.33 % for q1 (t +2.89, 426 cases). The heavy-volume column stays highest on both grid offsets (offset 0: +3.69, +2.08, +0.27 %; offset 1: +1.50, +0.93, +1.24 %).
- **F5:** The short-side cells that looked weak on one grid turned positive on the other, so neither is a pattern:
- **F6:** The other angles show nothing that stands out once the number of angles looked at is counted:

## Ideas
- No ideas: The brief's close-location fade appears on one grid offset only and reverses on the other (F1, F2), and no short-side pattern in rising calm survives both grids (F5, F6). Rising calm's drift of about +0.6 % per 2 days means a short would need a robust total fall well beyond the 0.30 % trade cost, which none of the angles above provides (F3). The one robust pattern, heavy relative volume followed by rises (F4), is long and outside this research's side.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

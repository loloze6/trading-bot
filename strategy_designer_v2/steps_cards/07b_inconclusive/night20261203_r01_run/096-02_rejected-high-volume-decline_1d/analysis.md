---
line: 7.b inconclusive
backtest: 096-02_rejected-high-volume-decline_1d
idea tested: 096-02_rejected-high-volume-decline
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.3768 USD
---
## Findings
- **F1:** The test's own result points against the idea. The slope of the drift-adjusted 3-day return on the volume forecast is -0.00016 with t -0.10 (134 cases, 119 days), so heavier volume says nothing about what follows. The mean drift-adjusted 3-day return on the cases is +1.45 % (t 1.40), a rise, which the short loses, and the book's Sharpe is -1.15.
- **F2:** Recomputed on the non-overlapping grid, rejected new-high days in rising agitated markets are followed by a rise at every horizon, not a fall: +1.2 % over 1 day (t 1.87, 59 cases), +4.1 % over 3 days (t 1.78, 53 cases), +4.4 % over 5 days (t 1.62) and +10.1 % over 10 days (t 1.69, 42 cases), all after the coin's drift is removed.
- **F3:** The volume grading the idea tests does not appear. Over 3 days the low, middle and high volume-ratio terciles are followed by +2.7 %, +8.4 % and +1.4 % (t 0.97, 1.45 and 0.80, about 18 cases each), all rises and not ordered by volume.
- **F4:** The rejection itself also grades the wrong way. The longest upper shadows (top tercile, against the coin's usual swing) are followed by +3.9 % over 3 days and +8.1 % over 5 days (t 2.10), while the shortest are followed by -0.1 % and -0.3 %. The lowest closes in the range are followed by +8.3 % over 3 days, against +0.1 % for the highest.
- **F5:** No part of the data shows a decline after rejected new highs. By coin, the 3-day move is +3.7 % for BTC (21 cases), +3.2 % for XMR (11) and +29 % for XRP (4); ETH (-0.3 %, t -0.09) and ZEC (-1.5 %, t -0.28) are near zero. By year it is positive or zero in 2017, 2019, 2020 and 2021.
- **F6:** Rejected new-high days are no weaker than new-high days that close near their high. Those closing in the upper half rise +2.2 % over 3 days (t 1.78, 103 cases). All rising agitated days together move +0.04 % (t 0.05, 475 cases). So the rejection carries no bearish information here; new highs in this regime are followed by continuation.

## Ideas
- No ideas: The theme's effect is not in the data. Rejected new-high days in rising agitated markets are followed by rises, which grow with the rejection rather than with a fall (F2, F4), with no volume grading (F3) and no coin or year where a short pays (F5), so no short idea on this theme is worth testing.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

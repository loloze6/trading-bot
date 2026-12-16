---
line: 7.c no effect
backtest: 133-02.e2.e3_heavy-down-day-absorbed_1d
idea tested: 133-02.e2.e3_heavy-down-day-absorbed
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4195 USD
---
## Findings
- **F1:** In rising calm the tested idea's own grading is not stable: at 3 days the heaviest third of down days relative to the 20-day mean volume shows +3.99 % unusual move (t 2.32, 48 cases, 36 days), but the lighter thirds show -0.06 % and +0.07 %. At 5 days the heaviest third turns to -1.66 % (t -0.82). The Spearman of the volume ratio on down days goes from +0.17 at 3 days to -0.15 at 5 days and -0.28 at 10 days (50 cases). Heavy down days are not reliably absorbed.
- **F2:** What does carry the rise in rising calm is the brief's own effect, volume leaning to up days. The top third of the share of the last 10 days' volume traded on up days is followed by these unusual moves, while the bottom third shows -0.05 %, -0.41 % and +0.90 %:
- **F3:** The up-volume lean survives price's own recent path, though weaker. After removing the 10-day return and the 10-day count of up days, the top third of the residual up-volume share is followed by +1.43 % over 3 days (t 1.86, 113 cases), against -0.34 % for the bottom third (t -0.41).
- **F4:** The lean holds across both halves of the explored windows and most coins:
- **F5:** Heavy volume on an up day also leads the next day. The top third of up days by volume relative to the 20-day mean shows +1.19 % the next day (t 2.50, 196 cases), against -0.75 % (t -2.42) for the lightest third. At 5 days the top third shows +8.71 % (t 2.32, 37 cases).
- **F6:** The tested book's size is too small to pay. Its unusual move is +0.17 % per case (t 0.43, 857 cases), half the 0.32 % cost of a trade. The top-third up-volume lean of F2 is about +2.4 % over 3 days, several times that cost, though on a third of the bars.

## Ideas
- `133-02.e2.e3.c1_up-day-volume-share-leads` (from F2, F3, F4, F6): In a rising calm market, the larger the share of a coin's volume over the last 10 days that traded on its up days, the more its price rises over the next 3 days.
- `133-02.e2.e3.c2_heavy-up-day-continues` (from F5, F1): In a rising calm market, the heavier a coin's volume on an up day relative to its 20-day mean volume, the more its price rises over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

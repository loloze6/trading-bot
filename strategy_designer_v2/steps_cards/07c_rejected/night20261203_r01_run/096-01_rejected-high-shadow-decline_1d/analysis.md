---
line: 7.c no effect
backtest: 096-01_rejected-high-shadow-decline_1d
idea tested: 096-01_rejected-high-shadow-decline
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.7764 USD
---
## Findings
- **F1:** In rising agitated markets, rejected new 20-day highs (close in the lower half of the range) were followed by rises, not falls, at every horizon. The drift-removed return was +1.16 % over 1 day (t 1.82, 58 cases), +3.98 % over 3 days (t 1.79, 52 cases, 48 days), +4.24 % over 5 days (t 1.61) and +10.59 % over 10 days (t 1.81). This matches the verdict's sign-flipped -1.67 % (t -1.54, 128 cases).
- **F2:** The grading by shadow length is reversed, and it is the only grading in these results with a t above 2. Rejected days in the longest-shadow tercile rose +5.27 % over 3 days (t 2.08) and +8.44 % over 5 days (t 2.49). The shortest-shadow tercile moved -0.17 % (t -0.08). Days with a shadow above the median rose +7.76 % over 3 days (t 2.22, 28 cases, only 25 % ending down). The Spearman correlation of shadow with the 3-day move was +0.27 (57 cases), against the verdict's -0.10 between |forecast| and the fall.
- **F3:** Volume adds nothing to the rejection. The high-volume tercile of rejected days moved +0.64 % over 3 days (t 0.40), the mid tercile +7.48 % (t 1.41) and the low tercile +2.54 % (t 0.90). The Spearman correlation of relative volume with the 3-day move was 0.001.
- **F4:** The rejection carries no bearish information against new highs that close near their high. Close-high new highs rose +2.21 % over 3 days (t 1.84, 103 cases), against +3.98 % for rejected days. The lowest close-location quartile rose +4.19 % (t 1.83) and the highest +3.09 % (t 1.74). The Spearman correlation of close location with the 3-day move was -0.05 (209 cases).
- **F5:** What the market did instead was continue after any new high in this regime. All new 20-day highs were followed by +1.95 % over 3 days (t 1.89, 120 cases) and +7.67 % over 10 days (t 2.17, 65 cases). All rising agitated days moved +0.04 % over 3 days (t 0.05, 475 cases).
- **F6:** The continuation only fades to about zero, and never turns into a fall, where the push is most extended. New highs in the top 20-day-return tercile moved -0.04 % over 3 days (t -0.02), and those in the top day-range tercile -0.34 % (t -0.21). The lower terciles rose +2.5 % to +5.3 % (t 2.1 to 2.6). The Spearman correlations with the 3-day move were -0.18 for the 20-day return and -0.12 for the range (209 cases). Even the top 20 % by range, at -0.80 % over 3 days (t -0.46), rose +6.89 % over 10 days.
- **F7:** Confirmation on the next day brings no decline either. Days after a rejected new high moved +1.87 % over 3 days (t 1.09, 57 cases). Days that closed below the rejection day's low moved +0.25 % over 3 days (t 0.07, 10 cases).
- **F8:** The rise after rejected highs is broad, and no coin or year shows a reliable fall. BTC rose +3.37 % (t 1.49) and XMR +3.25 % (t 1.78). ETH moved -0.29 % (t -0.10) and ZEC -1.52 % (t -0.31). By year, 2017 rose +2.32 %, 2021 +5.29 % and 2020 moved -0.01 %.
- **F9:** The book lost as a result. Its Sharpe was -1.46 and its yearly return -19.6 %. The total move per case was -2.12 % in the short's direction, against a trade cost of 0.29 %. No change of holding or sizing makes a short pay on a move that goes the wrong way.

## Ideas
- No ideas: In rising agitated markets, rejected new highs, longer shadows and heavy-volume pushes are followed by continued rises (F1, F2, F5), or at most by a flat drift where the push is most extended (F6), never by a fall a short could capture, so the theme's effect is not in the data on the short side.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

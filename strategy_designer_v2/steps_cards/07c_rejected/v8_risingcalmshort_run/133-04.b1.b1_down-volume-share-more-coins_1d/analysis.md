---
line: 7.c no effect
backtest: 133-04.b1.b1_down-volume-share-more-coins_1d
idea tested: 133-04.b1.b1_down-volume-share-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4506 USD
---
## Findings
- **F1:** In rising calm markets the coin went on rising instead of falling: with the 10-day return up, the short-side excess return was negative at every horizon (1 day -0.22 %, n 599; 10 days -3.03 %, n 56, t -1.34; 20 days -12.97 %, n 19, t -2.46). The step-5 size agrees: an unusual move of -0.90 % per case (t -0.77, 206 days) and a total move of -2.27 % against a cost of 0.30 % per trade.
- **F2:** The grading the brief predicts is present, but almost all of it sits on the long side. In rising calm, the Spearman correlation between the 10-day down-volume share and the short-side excess return was positive at every horizon (3 days 0.145, 10 days 0.163, 20 days 0.289). Yet the lowest share quintile rose +12.0 % over 10 days (excess -10.4 %), while the highest quintile only lagged the drift by +1.73 %. The low-share bars carry the effect, not falls after high shares.
- **F3:** The 10-day return filter in the tested idea removed the cases where the short works and kept the ones where it loses. With the 10-day return up, the bars outside the top share tercile rose hard (10 days excess -3.94 %, t -1.61, n 50; 20 days -14.61 %, t -2.76, n 18). Only 6 top-tercile cases at 10 days survived the filter (excess +4.60 %, t 0.91).
- **F4:** The effect grows with a longer volume window and a longer horizon. Over 20 days the rank correlation rose from 0.289 (10-day share) to 0.307 (20-day share) to 0.365 (30-day share). In the top tercile of the 30-day share, 66.7 % of cases fell, with a short-side excess of +9.63 % (t 1.61, n 12).
- **F5:** At a short horizon the 10-day share's top tercile was the only place a short paid before costs: over 3 days, excess +0.94 % (t 1.62, n 106), 51.9 % falls, rank correlation 0.145. Measuring the share from the open instead of the previous close gave the same picture (rank correlation 0.136 at 3 days, 0.160 at 10 days, 0.293 at 20 days).
- **F6:** The relation is not stable across coins or years, so it is fragile.
- **F7:** The book lost on most coins.

## Ideas
- `133-04.b1.b1.c1_monthly-down-volume-share-longer-hold` (from F2, F3, F4, F6): In a rising, calm market, the larger the share of the last 30 days' volume traded on the coin's down days, the more its price falls over the next 20 days.
- `133-04.b1.b1.c2_down-volume-share-short-horizon` (from F2, F5): In a rising, calm market, the larger the share of the last 10 days' volume traded on the coin's down days, the more its price falls over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

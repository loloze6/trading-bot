---
line: 7.e profitable but not proven
backtest: 061-01.d1.d1_rising-calm-big-day-follow-through_1d
idea tested: 061-01.d1.d1_rising-calm-big-day-follow-through
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5838 USD
---
## Findings
- **F1:** The book earns mostly from the market's own rise in rising calm, not from timing. On its 547 regime days it made 45.1 bps a day (Sharpe 2.25, t 2.76). Of that, 26.1 bps (58 %) is the position times the coin's mean daily return. Holding the same coins on the same coin-days made 40.0 bps (Sharpe 1.90).
- **F2:** Being in rising calm is itself the larger part of the edge, but it is not significant. Non-overlapping 5-day cells in rising calm end 1.11 % above the coins' all-window drift (strength 0.087, t 1.00 by day, 188 cases on 107 days). Rising agitated cells end only 0.18 % above it, and cells outside the regime 0.22 % below it.
- **F3:** The tested big-day signal depends on where the 5-day grid starts, so it is not a stable effect. Its slope t across the five grid offsets is 3.58, 1.08, 2.88, -2.16 and 1.63. At 10 days it is 2.79, 0.65, 1.14, 1.43 and 0.40. At 1 to 3 days it is -0.29, -1.03 and -1.75.
- **F4:** The book holds a position almost regardless of the signal, so it does not behave like a big-day trade. The average position is 0.82 the day after a day of -1 swing unit or lower, and 1.45 after a day of over +2 units. Those down-day positions carried a 101 bps next-day coin return. Trades last 14.4 days on average.
- **F5:** The gain is concentrated in a few trades and two windows. The top 10 of 325 trades carry 1,119 of the 2,692 summed net trade percent, and the top 5 % carry 1,519. Windows w14 and w15 carry 3.38 of the 4.36 summed daily book return, and w13 lost 0.55. 2020 holds 496 of the 1,159 in-regime coin-days.
- **F6:** The one timing variable that leans the same way across grid offsets is the coin's 20-day return in 30-day swing units, a multi-day stretch rather than a single day.
- **F7:** The per-coin results are thin and uneven. XRP and ZEC have the largest 5-day in-regime excess, +6.22 % and +7.82 %, but on only 13 and 12 cases. BTC is at +0.53 % on 59 cases, and ETH and XMR are slightly negative at -0.13 % and -0.19 %.

## Ideas
- No ideas: The book is paid by the drift of rising calm markets (F1, F2) plus a few trades in two windows (F5), and its only consistent timing lean is the 20-day stretch continuation that the map already holds in rising calm long (F6), while the brief's single big-day follow-through is not stable across grids or horizons (F3, F4).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

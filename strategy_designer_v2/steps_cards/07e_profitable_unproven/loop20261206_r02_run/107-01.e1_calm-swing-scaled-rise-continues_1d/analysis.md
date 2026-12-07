---
line: 7.e profitable but not proven
backtest: 107-01.e1_calm-swing-scaled-rise-continues_1d
idea tested: 107-01.e1_calm-swing-scaled-rise-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4247 USD
---
## Findings
- **F1:** The tested slope cannot be told from zero within the book's own regime days, and the book's gain is split between the market's rise and timing: the book earned 48.2 bps a day over 842 days of rising calm, of which 21.3 bps comes from the position times the coins' mean daily return and 27.3 bps from timing; days in a position show an excess over drift of only +12.1 bps with t 0.76 (1079 coin-days).
- **F2:** The gain sits in two coins and a few days: BTC (sum of daily book returns 2.44) and ETH (2.27) carry more than the whole total of 4.06, while LTC, BCH, ALGO and DOGE lose; the 10 best days give 46 % of the total, and 80 % of the 30 best book coin-days are BTC or ETH.
- **F3:** The strongest predictor of the next 10 days' excess return in rising calm is how near the close is to its 20-day highest close, not the tested forecast. Nearness to the high has rho 0.368 and slope t 2.91, with its quartiles going from -5.71 % to +10.95 % (q4 minus q1 t 3.28, 114 cases). The tested forecast has rho 0.159 and slope t 2.61. At 5 days, nearness to the high again leads with rho 0.230 and slope t 2.79 (231 cases).
- **F4:** The brief's own measure, the share of up days over 20 days, adds nothing: its 10-day slope t is 1.68 alone, and 0.27 once the 20-day return is held fixed (80 cases with a positive 20-day return; the 20-day return's own t there is 0.54).
- **F5:** Much of the book's edge is being flat after a 20-day fall inside rising calm. Grid cases with a negative 20-day return show a 10-day excess of -5.20 % (date-clustered t -2.11, 34 cases), against +4.08 % (t 1.57, 80 cases) for a positive one; the clip at 0 keeps the book out of the first group.
- **F6:** The book earns unevenly through a regime period and through the years. It made 100.3 bps a day in days 21–40 of a rising-calm period, against 10.4 bps in the first 20 days and 18.9 bps after day 80. By year it ran from +120.5 bps (2017) to -4.9 bps (2021).

## Ideas
- `107-01.e1.e1_calm-rise-near-recent-high` (from F3, F4, F5): In a rising, calm market, the closer a coin's close is to its highest close of the last 20 days, the more the coin rises over the next 10 days. A steady climb that keeps printing new highs continues; a rise that has already slipped back from its high does not.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

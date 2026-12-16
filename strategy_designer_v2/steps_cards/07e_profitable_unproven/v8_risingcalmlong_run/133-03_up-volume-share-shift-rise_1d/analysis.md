---
line: 7.e profitable but not proven
backtest: 133-03_up-volume-share-shift-rise_1d
idea tested: 133-03_up-volume-share-shift-rise
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5737 USD
---
## Findings
- **F1:** Inside rising calm, the book's gain is mostly timing rather than the market's own rise: of its 36.4 bps per coin-day, 12.7 bps comes from the market's rise and 24.3 bps from timing (t 3.00). The coin's next-day return was 73.9 bps on the 746 in-position coin-days, against 15.2 bps on the 518 flat ones.
- **F2:** The gain sits on the two longest-history coins plus XRP. Summed book returns are ETH 1.93, BTC 1.77 and XRP 0.89, against 0.12 for ZEC, 0.04 for BCH, and −0.06 and −0.11 for ATOM and DOGE. By window, w11, w14 and w15 add 0.94, 0.78 and 1.10, while w18 loses 0.20 over 232 days.
- **F3:** On the in-regime 5-day grid, the excess return points the idea's way on each of the three main coins when the forecast is on rather than off:
- **F4:** The on-minus-off gap holds at every horizon, but no single one reaches t 2:
- **F5:** The relation is not linear, which is why the plan's linear slope reads t 0.47 even though the idea's cases show an unusual move of +1.89 % (t 2.20, 250 days).
- **F6:** The effect belongs to the regime. Across all regimes, the raw change's rank correlation with the 5-day excess is 0.028, against 0.078 inside rising calm.

## Ideas
- `133-03.e1_up-volume-shift-ten-day-rise` (from F1, F3, F4, F6): In a rising calm market, the more a coin's share of volume on up days over the last 10 days exceeds its share over the 20 days before, the more its price rises over the next 10 days.
- `133-03.e2_extreme-up-volume-shift-rise` (from F1, F2, F5): In a rising calm market, the larger a coin's 10-day share of volume on up days, against the 20 days before, is compared with its own past swings in that share, the more its price rises over the next 5 days, with the rise concentrated in the largest shifts.
- `133-03.e3_absorbed-down-volume-shift-rise` (from F5, F6): In a rising calm market, the larger the shift of a coin's volume toward down days over the last 10 days, against the 20 days before, the more its price rises over the next 5 days, as quiet selling is absorbed within the uptrend.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

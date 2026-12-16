---
line: 7.e profitable but not proven
backtest: 133-02.e2_volume-lean-three-day-drift_1d
idea tested: 133-02.e2_volume-lean-three-day-drift
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4304 USD
---
## Findings
- **F1:** Of the book's mean of 29.7 bps a day over 1264 rising calm coin-days, 9.4 bps come from the market's own rise and 20.9 bps from timing. Days in a position saw a next-day coin return of +0.86 % (621 days) against +0.15 % on flat days (643 days), so the book earns mostly by being in at the right time, not from the drift.
- **F2:** The gain is concentrated. Without its best 5 % of regime days the book's mean falls from +29.7 bps to −14.6 bps (those days carry 147 % of the sum). ETH alone sums 2.04 of the book's 3.75 total. Among the trades, the top 10 % carry 2572 of 2896 summed points.
- **F3:** The lean's link to the next 3 days is carried by ETH. Its per-coin slope t is 3.29 on 122 grid cases, against 0.88 for BTC (126 cases), 0.68 for XRP, 0.59 for ZEC and −0.81 for BCH. Without ETH the book still earns 20.6 bps a day, and without windows w4 and w16 it earns 22.5 bps.
- **F4:** The test regressed on the clipped, standardised forecast (supporting t 0.98), so it did not measure the lean where it carries information. The raw 20-day log ratio of up-day to down-day mean volume predicts the drift-adjusted forward return, read on non-overlapping grids in rising calm, as follows:
- **F5:** The effect grows with the horizon and is graded across the lean's quintiles. From the lowest to the highest quintile, the excess move runs from −0.67 % to +1.60 % at 3 days, from −0.24 % to +4.02 % at 5 days, and from +0.65 % to +10.9 % at 10 days. A negative lean (down-day volume heavier) is followed by weaker moves than a positive one: Welch t 1.92 at 3 days and 2.58 at 10 days.
- **F6:** The lean and the 20-day return add to each other. Coin-days above the median on both show a +2.43 % excess over 3 days (110 cases), against −1.04 % when below on both (111 cases). Above on one only gives +0.27 % and +0.25 % (58 cases each).
- **F7:** In rising calm, a down day traded on volume above its 20-day mean is followed by a +3.42 % excess over 3 days (64 cases). Other days show −0.34 % (light down day, 80 cases), +0.56 % (heavy up day, 85 cases) and −0.53 % (light up day, 108 cases).

## Ideas
- `133-02.e2.e1_volume-lean-ten-day-drift` (from F4, F5, F1): In a rising calm market, the heavier a coin's mean volume on its up days than on its down days over the last 20 days, measured on the full graded scale from down-day-heavy to up-day-heavy, the more its price rises over the next 10 days.
- `133-02.e2.e2_volume-backed-rise-continues` (from F6, F4): In a rising calm market, the more a coin's last 20 days combine a large rise with mean volume heavier on up days than on down days, the more its price rises over the next 5 days.
- `133-02.e2.e3_heavy-down-day-absorbed` (from F7): In a rising calm market, the heavier a coin's volume on a down day relative to its 20-day mean volume, the more its price rises over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

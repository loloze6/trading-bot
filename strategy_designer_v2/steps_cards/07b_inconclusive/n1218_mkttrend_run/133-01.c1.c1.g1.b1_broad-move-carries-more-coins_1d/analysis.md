---
line: 7.b inconclusive
backtest: 133-01.c1.c1.g1.b1_broad-move-carries-more-coins_1d
idea tested: 133-01.c1.c1.g1.b1_broad-move-carries-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4084 USD
---
## Findings
- **F1:** The effect lives only where the coin lagged the market. On the coins whose own 3-day move fell short of the run's average 3-day move in that move's direction (53 % of the rising-regime cases), the forecast-weighted unusual 3-day return is +1.85 % with a day-clustered t of 3.06 (786 cases, 420 days). On the coins that led the market it is +0.67 % with t 0.63 (688 cases, 387 days). Pooling the two halves gives the whole sample's t of 1.92, under the bar of 2.
- **F2:** Among the lagging coins the effect is graded by the market move, as the idea says. By tercile of the forecast's size, the forecast-weighted unusual 3-day return is +0.49 % (t 1.37), then +1.81 % (t 2.17), then +3.28 % (t 2.08).
- **F3:** The size of the coin's own gap behind the market does not grade the effect. By tercile of the gap relative to the market move, the 3-day value is +2.04 %, +1.84 % and +1.67 % (t 2.10, 1.87, 2.30). Weighting the cases by the gap instead of the market move gives -0.65 % with t -0.45 (1,432 cases). So the lag is a condition, and the market move's size is what grades the effect.
- **F4:** The lagging coins' effect holds on both sides, at several horizons, and is large enough to cover costs.
- **F5:** The effect is uneven across years and absent in calm markets.
- **F6:** No more data is available. The tested idea already ran on all 19 coins and all four folds (983 grid days, 3,365 cases), so the remaining answer is to narrow the idea to where the effect shows: the coins that lagged.

## Ideas
- `133-01.c1.c1.g1.b1.b1_laggards-follow-broad-market-moves` (from F1, F2, F3, F4, F6): In a rising market, when a coin's own 3-day move has fallen short of the run's coins' average 3-day move in that move's direction, the larger that average move is against its usual 3-day swing, the further the coin moves the market's way over the next 3 days: up after broad rises, down after broad falls.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 133-03_small-trade-burst-move-reverts_1d
idea tested: 133-03_small-trade-burst-move-reverts
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4122 USD
---
## Findings
- **F1:** Within the tested situation (trade count above its prior 30-day mean and average trade size below its own), the next 2 days split by the day's direction. After down days the raw 2-day excess return is +1.72 % (249 cases on 160 days, t 2.12). After up days it is +0.27 % (309 cases, t 0.32), the wrong side for a fade. The tested idea's effect is a rebound after crowd-driven falls, not a give-back on both sides.
- **F2:** The down-day rebound is graded by the idea's own product (the day's move in usual moves × the count's excess × the size's shortfall). By tercile of that product it rises -1.07 % (t -1.23), +2.50 % (t 1.83), +3.75 % (t 2.61, 83 cases on 56 days). The correlation of the product with the 2-day excess is +0.17.
- **F3:** Down days outside the situation do not rebound: -0.24 % over 2 days (1051 cases on 429 days, t -0.57). So the rebound belongs to the small-trade burst, not to falling days in general.
- **F4:** The down-day rebound points the same way in both parts of the explored windows. It is +0.82 % in w1–w13 (102 cases, t 0.87) and +2.35 % in w14–w18 (147 cases, t 1.94).
- **F5:** The rebound is strongest outside falling trends: +3.55 % in rising (93 cases, t 2.35), +3.10 % in choppy (45 cases, t 2.04), -0.08 % in falling (94 cases, t -0.10). It is not cleanly one regime, since it holds in two trend states.
- **F6:** The book loses mostly where it fades up days or trades with no settled regime: -21.8 bps per coin-day in rising calm (412) and -26.1 bps in regime unknown/not ready (640). In falling calm, the coin's own 2-day excess is -0.84 % (t -2.72); there, buying after drops fights the drift.
- **F7:** The per-case move is large against the cost. The down-day-only situation moves +1.72 % per case over 2 days, about 5 times the 0.34 % one trade cost. The two-sided tested idea moved +0.30 %, 0.9 times the cost.
- **F8:** Other angles gave nothing that stood out after this many looks. These were 3-day moves followed over 5 days (only w14–w18, t 2.69; w1–w13 t 0.48), weekday (t within ±2.3, no structure) and count or size quintiles taken alone.

## Ideas
- `133-03.g1_crowd-selloff-burst-rebounds` (from F1, F2, F3, F4, F7): A coin's one-day fall made on a day when its number of trades jumps above its own 30-day norm while its average trade size falls below its norm is followed by a rise over the next 2 days. The bigger the fall in usual moves, the count jump and the size drop together, the larger the rise.
- `133-03.g2_uptrend-crowd-selloff-rebound` (from F1, F2, F5): In a rising market, a coin's one-day fall made on a day when its number of trades jumps above its own 30-day norm while its average trade size falls below its norm is followed by a rise over the next 2 days. The larger the fall, the count jump and the size drop together, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

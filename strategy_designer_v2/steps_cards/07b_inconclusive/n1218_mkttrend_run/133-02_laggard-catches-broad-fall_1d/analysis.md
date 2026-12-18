---
line: 7.b inconclusive
backtest: 133-02_laggard-catches-broad-fall_1d
idea tested: 133-02_laggard-catches-broad-fall
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.4278 USD
---
## Findings
- **F1:** Over 5 days the laggard does not fall more than the market. On my 5-day grid of short bars (416 cases, 160 days), its unusual move is +2.32 % (t 2.17), but the run's coins fall +0.54 % in the short direction, so the coin minus the market is only +0.23 % (t 0.56): it does not close its gap by moving itself.
- **F2:** The catch-up is not there at any horizon. The coin's move against the market is +0.15 % at 1 day (t 1.30, 784 days), +0.06 % at 3 days (t 0.27) and −1.42 % at 10 days (t −1.05), so the gap never closes in the market's direction.
- **F3:** The grading by the gap runs against the idea. The narrowest gap quartile has the largest unusual move (+3.92 %, t 2.65) and the widest has +2.10 % (t 1.22). The coin's move against the market goes from +0.68 % to −0.25 %. This matches step 5's failed check: the top half of the forecast earned −0.65 % less than the bottom half.
- **F4:** The gradings by fall size and forecast size do not hold either. The deepest quartile of the market's 3-day fall gives +1.57 % (t 0.79), against +4.71 % (t 1.90) for the third quartile. The forecast quartiles give +2.17 %, +1.93 %, +3.20 % and +1.99 %, with no order.
- **F5:** The effect is mixed across years and is not confined to one regime. By year it runs from +4.83 % (2018, t 2.24) to −3.27 % (2017) and −1.09 % (2020). No trend or agitation regime reaches t 2 (rising +2.48 % t 1.67, falling +2.50 % t 1.53, choppy +1.65 % t 0.99). So no condition isolates it.
- **F6:** Step 5's near-significant unusual move (+0.62 %, t 1.97) is mostly the coins' positive drift removed in the short direction (−0.78 %) plus the market's own continued fall. The total move per case is −0.17 %, about −0.5 times the 0.32 % cost of a trade. The book lost 11.2 % a year (Sharpe −0.41).

## Ideas
- No ideas: the theme's effect is not in the data. A coin that lagged a broad fall only moves with the market afterwards: it falls +0.23 % more than the market over 5 days, with t 0.56 (F1, F2). The larger the gap, the less it catches up (F3). No regime or subset holds the effect (F4, F5). More data would only sharpen the market's own move, not the laggard's catch-up.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

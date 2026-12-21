---
line: 7.c no effect
backtest: 133-02_broad-rise-coin-pulls-back_1d
idea tested: 133-02_broad-rise-coin-pulls-back
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4517 USD
---
## Findings
- **F1:** The tested pullback is not there. After a broad 3-day rise (the coin up and more than half of the other coins up), the coin's 5-day unusual move in the long direction is +0.60 % when 75-100 % of the others rose (396 cases, t 0.34) and +1.84 % when 50-75 % rose (79 cases, t 0.92). The verdict's short cases give -0.03 % (t -0.07, 3625 cases, 798 days).
- **F2:** The pullback is not graded by the size of the rise. Across the five quintiles of the 3-day rise, the 5-day long-direction unusual move is +1.44 %, -1.36 %, +2.05 %, -0.64 % and +2.52 % (95 cases each, every |t| under 1.4). The plan's upper-minus-lower split of |forecast| is also negative, at -1.57 %.
- **F3:** The pullback after a broad rise does show in a choppy trend, at every horizon:
- **F4:** Inside the choppy trend, the smaller rises pull back more than the larger ones. The lower half of the rise (in units of the coin's 60-day swing) gives -2.52 % (47 cases, t -1.32), the upper half -0.74 % (t -0.52). So the choppy pullback is not graded by the size of the rise.
- **F5:** What the market did instead on the mirror side is continue. After a broad 3-day fall (the coin down and fewer than half of the others up), the 5-day unusual move in the long direction is:
- **F6:** The continuation after a broad fall grows with how broad the fall is. When 0-10 % of the others rose it is -2.26 % (351 cases, t -1.68), at 10-25 % it is -1.79 % (66 cases), and at 25-50 % it is +2.21 % (51 cases).
- **F7:** Broad moves follow through rather than revert, against the brief's contrast. Over 5 days, the unusual move in the direction of the coin's own 3-day move is +1.25 % after broad moves (943 cases, t 1.23, 256 days) and -0.52 % after moves the market did not share (337 cases, t -0.67).
- **F8:** The book lost money: Sharpe -1.045 and a yearly return of -33.3 % over 10.58 years. Its total move per case, -0.74 % in the short direction, is -2.2 times the 0.33 % cost of a trade.

## Ideas
- `133-02.c1_calm-broad-fall-continues` (from F5, F6, F7): In a calm market, when a coin has fallen over the last 3 days while most of the run's other coins fell with it, it keeps falling over the next 5 days. The further fall is larger the larger the share of other coins that fell alongside it.
- `133-02.c2_choppy-broad-rise-pulls-back` (from F3, F4, F1): In a choppy market, when a coin has risen over the last 3 days while most of the run's coins rose with it, it falls back over the next 5 days. The pullback is larger the larger the share of coins that rose alongside it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

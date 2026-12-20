---
line: 7.d confirmed, not profitable
backtest: 134-01_absolute-shock-next-day-premium_1d
idea tested: 134-01_absolute-shock-next-day-premium
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5462 USD
---
## Findings
- **F1:** The Calmar check failed (0.74 against 0.75) because of two long falls. The deepest fall was −35.0 % over 530 days in w7, while the coins' daily returns summed to −48.9 % and 57 % of its coin-days were in a falling trend. The next was −32.9 % over 406 days in w11, with 47 % of coin-days falling. The book stayed long the whole time, with a mean position of 0.27 and 0.30.
- **F2:** In the two windows of the deepest falls, the next-day excess return was negative in every shock quintile, from −1.51 % to −0.46 %. Even the largest shocks lost (−0.46 %). The book's summed gain there was −0.24 in quintile 2 and −0.15 in quintile 3, so inside those falls the premium did not exist.
- **F3:** The effect lives outside falling trends. In the top shock quintile, the next-day excess was +1.11 % in rising and +0.94 % in choppy trends, but −0.12 % in falling ones. The day-clustered slope t was 2.40 in rising (3,969 coin-days), 1.79 in choppy (2,102) and 0.67 in falling (2,717).
- **F4:** The "not falling" condition is not an effect of its own. On rising or choppy bars without a large shock (quintiles 0 to 2), the next-day excess was −0.07 %, +0.09 % and −0.22 % (rising) and −0.34 %, −0.38 % and −0.34 % (choppy). The same regimes with a top-quintile shock gave +1.11 % and +0.94 %. This fits the brief's risk-bearing theory: in a falling market, sellers who cut after a shock keep selling, so the overnight holder is not paid.
- **F5:** I re-simulated the book with simplified vol-target sizing and 0.14 % cost per side, so the levels differ from the record and only the comparison holds. Grading the position by how far the shock exceeds the coin's median shock, and staying flat in falling trends, gave Sharpe 1.55, deepest fall −16.7 % and Calmar 2.14. The tested design under the same simulation gave Sharpe 1.40, deepest fall −35.1 % and Calmar 1.23.
- **F6:** The idea's size over all cases is about zero (+0.00 %, t 0.01). The gain is concentrated in the largest shocks: the excess was +0.53 % in the top quintile (twice the 0.28 % cost of a trade) and +0.18 % in the fourth, against −0.33 % to −0.17 % below. The book's own gain per coin-day was 0.42 % in the top quintile and 0.02 % in the lowest. The book's edge over holding was only +0.007 Sharpe, because it was long 100 % of days and the bottom quintiles carried only drift.
- **F7:** The two signs differ in strength. The top-quintile excess was +1.26 % after down days and +0.45 % after up days. Yet a down-only version had a Calmar of only 0.47 with a deepest fall of −18.5 % in the same simulation, so dropping the up side does not fix the falls.

## Ideas
- `134-01.d1_rising-market-shock-next-day-premium` (from F1, F3, F4, F5, F6): In a rising market, the further the last day's move in absolute size exceeds the coin's usual day size, measured against its 20-day standard deviation of daily returns, the larger the coin's rise over the next day, whether that day went up or down.
- `134-01.d2_choppy-market-shock-next-day-premium` (from F2, F3, F4, F5, F6): In a choppy market, the further the last day's move in absolute size exceeds the coin's usual day size, measured against its 20-day standard deviation of daily returns, the larger the coin's rise over the next day, whether that day went up or down.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 098-02.g1.g1.g1_thin-volume-high-close-fade_1d
idea tested: 098-02.g1.g1.g1_thin-volume-high-close-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4113 USD
---
## Findings
- **F1:** Among rising-calm grid bars closing in the upper half of their range (375 cases), the weaker the coin's past 5-day return scaled by its 20-day daily swing, the larger the 2-day short-side unusual move: the lowest quartile gives +2.03 % (t 2.80, 94 cases on 70 days), the highest gives −1.77 % (t −1.78, 94 cases on 75 days), and the rank correlation is −0.15 over 375 cases (about t −2.9). This was the steepest gradient of the roughly 15 angles examined.
- **F2:** Across all rising-calm grid bars (587 cases on 333 days) the 2-day short-side unusual move is −0.02 % (t −0.05). The edge is not the regime itself, and after the strongest 5-day scaled runs the coin keeps rising: the top quintile gives −1.64 % (t −1.89) and the bottom quintile +0.81 %.
- **F3:** The brief's own situation is reversed in these bars: the largest scaled one-day rises (top zret quintile) give +0.09 % (t 0.12). High closes on the largest rises (zret top two quintiles × location top two quintiles) give +1.10 % (t 1.86, 172 cases). So the give-back does not grow with the size of the rise.
- **F4:** The tested thin-volume grading is weak in the explore half. Among high closes, the volume-ratio quartiles run +1.16 %, −0.03 %, +1.13 %, −1.38 % (rank correlation −0.07, about t −1.4). The backtest's |forecast| quartiles are not monotone (+1.04 %, +0.75 %, +1.91 %, +0.08 %), in line with step 5's failed supporting check (−0.16 %).
- **F5:** Among high closes, narrow-range days fade more than wide ones: the range-expansion quartiles give +0.69 %, +1.44 % (t 2.41), −0.29 % and −0.99 % (t −1.32), with rank correlation −0.11 (about t −2.1). This is weaker than F1 and could be chance given the number of angles examined.
- **F6:** The effect is uneven across coins and windows. By coin, ADA gives +2.34 % (t 3.10, 28 cases) while BTC gives −0.36 % (192 cases) and ETH −0.42 % (183 cases). By window, w15 gives −2.07 % (t −2.82) against w18 at +1.25 % (t 1.63). The book lost −15.3 % a year (Sharpe −0.45), even though the measured unusual move per case is 2.4 times the 0.29 % trade cost, because the coins' normal drift works against the short (−0.33 % per case).

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `098-02.g1.g1.g1.g1_calm-uptrend-relief-close-fade` (from F1, F2, F3): In a rising, calm market, a day that closes near its high after a weak past five days, measured against the coin's usual daily swing, is followed by a fall over the next two days. The weaker the five-day return before that high close, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

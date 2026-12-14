---
line: 7.b inconclusive
backtest: 087-02_swing-scaled-month-high-gap_1d
idea tested: 087-02_swing-scaled-month-high-gap
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 0
cost: 0.2170 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts, but the book loses. The nearest tercile's 3-day excess return minus the farthest tercile's is −1.46 % (Welch t −2.02, 272 cases per tercile). The supporting mean gain is −0.27 %, because the short is held on every case and the cases as a whole rose. Their unusual move was +0.21 % against the short (t 0.41, 281 days).
- **F2:** The difference is driven by the far cases rebounding, not by the near cases falling. On the explore half's 3-day grid (377 in-regime cases), the 3-day excess return is +1.09 % for the farthest tercile, +0.44 % for the middle and −0.42 % for the nearest. The nearest tercile on its own has t −0.61.
- **F3:** The ordering is graded and monotonic over the gap quintiles (75–76 cases each). The 3-day excess return runs +1.40 %, +0.62 %, +0.39 %, −0.20 %, −0.59 % from farthest to nearest. The 10-day total move runs +2.08 %, +0.89 %, +0.48 %, −0.58 %, −1.90 %. Only the two nearest quintiles carry a fall the short can earn.
- **F4:** The near–far difference grows with the horizon. Its Welch t is −1.69 at 1 day, −1.87 at 3, −1.90 at 5 and −2.34 at 10 (excess near −0.43 % against far +2.47 % at 10 days). The plan's 3-day horizon reads the effect where it is weakest.
- **F5:** Closes within about one 30-day swing of the month's closing high (124 cases) fall 0.85 % over 3 days and 1.61 % over 10 days in total. The 3-day fall is 2.7 times one trade's cost of 0.31 %, the 10-day fall 5 times. Neither can yet be told from noise: the unusual-move t, read by day, is −0.65 and −0.79.
- **F6:** The near cases fall on most coins. The nearest tercile's 3-day excess return is −0.61 % on BTC, −2.18 % on DOGE, −1.20 % on XMR and −1.29 % on ZEC, but +1.04 % on ADA and +1.07 % on ATOM (10–29 cases each).

## Ideas
- `087-02.b1_near-high-fade-ten-days` (from F2, F3, F4, F5): In a falling, agitated market, among closes that sit close to the coin's highest close of the past 30 days, the smaller the gap between the close and that high, measured in units of its 30-day daily swing, the larger its fall over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

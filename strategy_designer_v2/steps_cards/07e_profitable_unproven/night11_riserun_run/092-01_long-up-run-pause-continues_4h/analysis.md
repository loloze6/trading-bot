---
line: 7.e profitable but not proven
backtest: 092-01_long-up-run-pause-continues_4h
idea tested: 092-01_long-up-run-pause-continues
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4603 USD
---
## Findings
- **F1:** The book's gain is the market's own rise, not timing. Its mean daily return is 0.00150. The position held times the coin's mean daily return over all windows accounts for 0.00156 of that, which leaves timing at −0.00006. The book holds an average position of 0.40, its daily returns correlate 0.85 with holding the coins, and holding earns 0.00426 a day.
- **F2:** The book earns where the coin rises. On days when the coin's 60-day return is rising (above +10 %), the book's mean daily return is +0.00314 over 2268 coin-days. On choppy days it is +0.00038 (799 coin-days) and on falling days −0.00037 (1908 coin-days). Timing is negative on 12 of the 18 windows, for example w9 −0.0045 and w12 −0.0026.
- **F3:** The idea's grading is present, but its level is not. On the non-overlapping 18-bar grid, the unusual move rises steadily with run length:
- **F4:** The continuation after long runs lives in rising markets.
- **F5:** Inside rising markets, the effect sits in calm ones. Grid cases with runs of 4 or more give:
- **F6:** In falling markets, short up runs of 1–2 bars are followed by an unusual −1.58 % over 18 bars (t −2.59, 440 cases, 184 days). That is the relief-run fade of the source brief 091, which the falling short cells of the map already hold (the 074 family), so it is not a discovery.

## Ideas
- `092-01.e1_calm-uptrend-run-pause-continues` (from F3, F4, F5): In a rising, calm market, when an unbroken run of rising 4-hour bars ends with its first down bar, the coin rises further over the next three days, and the more rising bars the run lasted, the larger that rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.e profitable but not proven
backtest: 107-02.e1_calm-rise-five-day-continuation_1d
idea tested: 107-02.e1_calm-rise-five-day-continuation
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4139 USD
---
## Findings
- **F1:** Within rising calm, the book's gain rests on very few days: over 388 regime days its summed daily returns total 1.68, and the 10 best days alone give 1.63 (the 20 best give 2.27, the 10 worst −0.83). Across its 143 trades the mean net is +6.7 % but the median is −1.2 %, only 45 % of trades win, and the 5 best trades give 720 of the 962 summed points.
- **F2:** The book's mean of 43.4 bps a day (t 1.98, 388 days) splits into 16.8 bps from the coins' own rise and 27.1 bps of timing, and the timing has t 1.25. Holding the same coin-days earns 35.7 bps a day (Sharpe 1.37 against the book's 1.92), so the excess over holding cannot be told from noise.
- **F3:** The gain comes from a few coins and periods. By coin, ETH gives +0.63, XRP +0.58 and XMR +0.34, against BCH −0.39 and LTC −0.50. By window, w14 gives +0.65 and w11 +0.41, against w18 −0.24 and w13 −0.18. By year, 2019 gives +0.40 and 2020 +0.41, against 2021 −0.12.
- **F4:** Next-day returns are not graded by position size: days with a position above 1.0 have an excess of +20.5 bps (143 coin-days), positions of 0 to 0.5 have −74.8 bps (181), and flat days have +39.6 bps (83). The book is not earning from sizing up on stronger 5-day rises.
- **F5:** Measured on the raw 5-day return (not the plan's forecast standardised against its own past 60 values), on one non-overlapping grid of rising-calm cases, the slope t grows with the horizon: 0.67 at 1 day (572 cases), 1.12 at 3 days (185), 1.60 at 5 days (108), 4.69 at 10 days (52) and 2.99 at 20 days (23). The step-5 slope on the standardised forecast was 0.74.
- **F6:** At 10 days the raw-rise grading comes mostly from the weak side. The lowest third of 5-day rises is followed by −9.9 % excess (t −3.55, 17 cases), the highest third by +9.0 % (t 1.52, 18 cases). At 20 days the figures are −21.5 % (t −2.48, 8 cases) and +13.4 % (t 1.47, 8 cases). These are small samples on one grid offset, five coins only.

## Ideas
- `107-02.e1.e1_calm-rise-five-day-twenty` (from F5, F6, F2): In a rising, calm market, the larger a coin's rise over the last 5 days in plain percentage terms, the more it rises over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

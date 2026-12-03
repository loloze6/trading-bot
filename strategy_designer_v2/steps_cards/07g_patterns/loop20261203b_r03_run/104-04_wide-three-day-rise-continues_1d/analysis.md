---
line: 7.g patterns
backtest: 104-04_wide-three-day-rise-continues_1d
idea tested: 104-04_wide-three-day-rise-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3689 USD
---
## Findings
- **F1:** In rising agitated bars, the 3-day mean volume divided by the 20-day mean volume ranks positively with the next 5 days' excess return on all five non-overlapping grid offsets (Spearman rho 0.270, 0.185, 0.221, 0.093, 0.117; slope t 1.89, 3.12, 2.00, -0.06, 0.49; about 100 to 115 cases per offset). It is the only measure besides nearness to the high whose sign held on every offset.
- **F2:** The tested range multiple is not stable. Over all rising agitated bars its slope t across the five offsets is 1.57, 1.96, -0.30, -0.90, 1.09. Among bars that closed above 3 days ago, its rank correlation with the 5-day excess return is 0.380 on offset 0 but 0.014, 0.149, 0.069 and 0.207 on the others (51 to 70 cases each). The striking top quartile on offset 0 (+8.05 %, t 3.42) rests on 14 cases.
- **F3:** The idea's size is below the cost of a trade. The unusual move is +0.06 % per case over 5 days (t 0.08, 283 days), 0.001 of the usual 11.22 % move. The total move is +0.62 %, against a 0.32 % round-trip cost. The book's Sharpe is 0.66, but its Calmar of 0.52 fails the bar.
- **F4:** Nearness to the 40-day high ranks positively with the 5-day excess return on all five offsets (rho 0.262, 0.050, 0.042, 0.120, 0.091; slope t 2.41, 1.76, 1.90, 1.59, 1.09), and the 20-day version does so on offset 0 (top quartile +7.5 %, t 1.93). This is the "nearness to high / twenty-day strength" effect the map already holds in rising agitated, long (034-01, 103-02.d1.e2), so it is not a discovery.
- **F5:** The 20-day daily volatility ranks negatively with the 5-day excess return on all five offsets (rho -0.177 to -0.038), but every slope t is under 1.4 in absolute value, so this cannot be told from chance.
- **F6:** The explore half's rising agitated grid is thin and uneven. Offset 0 has 115 cases, from ETH (50), XMR (38) and XRP (27) only, and most of them fall in windows w15 and w16 (24 and 50 cases). Any pattern here rests on few independent periods.

## Ideas
- `104-04.g1_agitated-uptrend-volume-burst-continuation` (from F1, F2, F3): In a rising, agitated market, the heavier a coin's traded volume over the last 3 days against its average daily volume over the past 20 days, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

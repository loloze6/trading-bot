---
line: 7.b inconclusive
backtest: 064-01.g2.c2.b1_volume-growth-fades-more-coins_1d
idea tested: 064-01.g2.c2.b1_volume-growth-fades-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3777 USD
---
## Findings
- **F1:** In the explore half, on the pooled 20-day grid in rising agitated markets (62 cases), the plan's forecast (the volume change standardised over 60 days) gives a slope t of 1.53, while the raw 30-day log volume change on the same cases gives a slope t of 2.78 (raw recorded on 100 % of the cases); the standardisation dilutes the volume growth the idea is about.
- **F2:** The effect sits on the short side, where volume grew: those 23 cases have a mean 20-day excess return of -6.8 %, and inside them the size of the growth predicts the fall with t 2.13; the top raw-growth quartile has -8.7 % excess against +9.5 % for the most-shrunk quartile.
- **F3:** At 40 days the short side is stronger: 11 cases with grown volume have a mean excess of -30.5 % (t 3.37), the top raw-growth quartile -38.1 % against about 0 for the other three, and the raw slope t is 2.71; at 30 days, however, the slope t is 0.06, so the horizon reading is noisy on few cases.
- **F4:** BTC runs against the idea: its 20-day slope t is -2.08 on 30 cases, with +17.3 % excess after grown volume, while ETH, XMR, XRP and ZEC have positive t of 0.3 to 2.8. By year, 2020 and 2021 show it (raw t 2.45 and 2.86) and 2017 and 2019 do not (-0.05 and -1.91).
- **F5:** The tested both-sided book's size is noise: an unusual move of +0.31 % per case (t 0.12, 147 days), strength -0.012 against a usual move of 23.73 %, below one trade's 0.29 % cost. The book's Sharpe is -0.73, so the long half on shrunk volume adds nothing while the grown-volume short half carries the signal (F2, F3).

## Ideas
- `064-01.g2.c2.b1.b1_grown-volume-short-only` (from F1, F2, F4, F5): In a rising, agitated market, the more a coin's total volume over the last 30 days has grown against the 30 days before, the more it falls over the next 20 days, the coin falling only after its volume has grown.
- `064-01.g2.c2.b1.b2_grown-volume-forty-day-fade` (from F1, F3, F5): In a rising, agitated market, the more a coin's total volume over the last 30 days has grown against the 30 days before, the more it falls over the next 40 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.c no effect
backtest: 096-03_close-near-holders-cost_1d
idea tested: 096-03_close-near-holders-cost
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3954 USD
---
## Findings
- **F1:** In falling calm, the effect runs the opposite way to the tested idea: on the non-overlapping grid, the short-signed excess return rises with the close's percent gap below the 200-day VWAP at every horizon. The day-clustered slope is +0.034 pts per gap point at 3 days (t 1.33, 306 cases, 160 days), +0.051 at 5 days (t 1.09, 181 cases, 96 days), +0.103 at 10 days (t 1.11, 90 cases, 47 days) and +0.306 at 20 days (t 1.58, 45 cases, 23 days). The Spearman rho between the gap and the short excess grows with the horizon from 0.04 at 1 day to 0.10 at 5, 0.14 at 10 and 0.25 at 20.
- **F2:** The farthest-below closes carry the fall. Over 10 days, the farthest gap quartile (42 % to 61 % below the VWAP) gives a short excess of +6.5 % (t 1.94, 23 cases) and a total move of +3.2 %. The nearest quartile (2 % to 16 % below) gives +1.6 % (t 0.62) and a total move of -1.6 %. Over 20 days the farthest quartile gives +10.5 % excess and +4.2 % total (t 1.55, 11 cases), against -0.2 % excess and -7.2 % total for the nearest.
- **F3:** The brief's own case of a rally that stays far below the average shows the opposite of "fades less". Over 10 days, after a 5-day rise, closes farther than the median below the VWAP give a short excess of +7.0 % (t 2.28, 16 cases, 12 days) and a total move of +3.9 %. Closes nearer than the median give +1.0 % (t 0.47, 27 cases) and a total move of -2.2 %. Inside rallies the slope on the gap is +0.18 pts per point (t 1.52, 43 cases).
- **F4:** The pattern is not stable across years or coins. At 5 days the slope on the gap is negative in 2020 (t -2.32, 33 cases) and in 2021 (t -2.96, 14 cases), and positive only in 2019 (t 0.86). By coin it is positive only for LTC (t 1.19, 86 cases), against BTC -0.15 and XMR -0.36. The far cases sit mostly in w8, w9 and w12, which are positive, against w13 and w18, which are negative.
- **F5:** The calm-against-agitated contrast in the brief does hold at the level of the regime. At 5 days, falling calm gives a short excess of +1.07 % (t 1.57, 181 cases), while falling agitated gives -1.71 % (t -1.83, 95 cases). Its total move in falling calm is still -0.42 %, because the coins' own drift is up. This matches the step-5 size: unusual move +0.07 % with t 0.09, total move -0.34 % against a trade cost of 0.32 %.

## Ideas
- `096-03.c1_deep-below-cost-keeps-falling` (from F1, F2, F4): In a falling, calm market, the farther a coin's close sits below its 200-day volume-weighted average price, the more the coin falls over the next 10 days.
- `096-03.c2_deep-below-rally-fades` (from F3, F1, F5): In a falling, calm market, after a coin's 5-day rise, the farther its close still sits below its 200-day volume-weighted average price, the more the coin falls over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

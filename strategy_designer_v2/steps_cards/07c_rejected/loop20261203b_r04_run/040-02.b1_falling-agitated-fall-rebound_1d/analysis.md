---
line: 7.c no effect
backtest: 040-02.b1_falling-agitated-fall-rebound_1d
idea tested: 040-02.b1_falling-agitated-fall-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4269 USD
---
## Findings
- **F1:** In falling agitated bars of the explore half, the next-day rebound after a down day grows with the fall measured in units of the coin's usual daily swing: the slope of next-day excess return on the fall over the 60-day daily standard deviation is +0.026 per unit (day-clustered t 2.22, 161 down days). The same fall measured in raw percent, as the plan used, gives t 0.99 (195 cases), and t 1.00 when winsorised.
- **F2:** The rebound after a swing-scaled fall is larger over two days than over one. The slope on the 2-day excess return is +0.043 per unit of usual swing (day-clustered t 2.99, 161 cases), against +0.026 (t 2.22) over 1 day. On a non-overlapping 2-day grid the down-day slope on z is -0.048 (t -2.87, 74 cases).
- **F3:** The rebound sits in the larger falls. Over 1 day, the top two quartiles of down days (mean falls 3.3 % and 6.2 %) are followed by +1.44 % and +1.49 % excess, against +0.24 % and -0.12 % for the two smallest quartiles (falls of 0.5 % and 1.6 %). Over 2 days the largest quartile gives +2.45 %, against -0.74 % for the smallest.
- **F4:** A fall over several days, scaled by the usual swing, also predicts the next day's rebound inside falling agitated markets. The slope of next-day excess return on the 3-day return over (swing × √3), on down stretches, is -0.052 (t -4.16, 168 cases). In raw percent the 3-day fall's slope has t 1.95 (201 cases, 95 days), and its top quartile (mean fall 9.5 %) gives +1.72 % next day against -0.85 % for the smallest quartile.
- **F5:** The rebound after down days is stronger in falling agitated markets than elsewhere. The down-day slope on z at 1 day is -0.026 in the regime (t -2.80, 161 cases) against -0.009 outside it (t -4.27, 1890 cases).
- **F6:** The tested idea is not on the full data and is weak in the explore half. Step 5 found a slope t of 0.89 on all windows (1187 bars, 576 days), with an unusual move of +0.01 % per case (t 0.04). In the explore half the recorded forecast's slope has t 1.77 (195 bars, 89 days). It is positive in every year but not significant in any (2020 t 1.20, 2021 t 1.43, 2019 t -0.01). The book loses overall (Sharpe -0.13), so the held-out windows went the other way.
- **F7:** Where the down day closes in its range adds nothing to the rebound. The slope of 1-day excess return on close location, on down days in the regime, is -0.013 (t -0.81, 161 cases).
- **F8:** The idea's move is far below the cost of a trade. Its 1-day total move per case is +0.11 % against a cost of 0.33 % per round trip (0.3×). A larger move would need the 2-day horizon (F2), the larger falls (F3) or the multi-day fall (F4).

## Ideas
- `040-02.b1.c1_swing-scaled-fall-two-day-rebound` (from F1, F2, F3, F5, F8): In a falling, agitated market, the larger a coin's one-day fall measured against its usual daily swing over the past two months, the larger its rise over the next two days.
- `040-02.b1.c2_three-day-slide-next-day-rebound` (from F4, F5, F8): In a falling, agitated market, the larger a coin's three-day fall measured against its usual daily swing over the past two months, the larger its rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

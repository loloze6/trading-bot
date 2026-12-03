---
line: 7.e profitable but not proven
backtest: 063-01.d2.e1.e1.e1.e2.e2.e2_calm-five-day-rise-continues_1d
idea tested: 063-01.d2.e1.e1.e1.e2.e2.e2_calm-five-day-rise-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4099 USD
---
## Findings
- **F1:** About half of the book's gain is the market's own rise, not timing: on 956 rising-calm coin-days the book earns 32.5 bps a day, of which 17.6 bps is the position (mean 0.60) times the coin's drift and 14.9 bps is timing, and the timing cannot be told from 0 (t 1.23).
- **F2:** The gain rests on a few days: the 10 best coin-days sum to 2.05 of the book's 3.11 summed return, and only 41 % of coin-days are positive. The book's regime-day Sharpe falls from 2.03 to 0.71 without its 10 best days, and to -0.36 without its 20 best.
- **F3:** The gain comes from one period: 2020 gives 2.00 of the 3.11 summed return (w14 1.32, w15 0.74, w11 0.82). In 2021 (w18) the book loses 0.15 over 209 coin-days, with timing at -15.4 bps.
- **F4:** The effect is not linear in the forecast; it lives in the largest rises. Next-day excess is +90 bps (t 2.23, 191 coin-days) in the top forecast band (15 to 20) and -64 bps (t -2.09, 159) in the lowest positive band (0 to 5); the middle bands are near 0 (+18 and +10 bps, t 0.5 and 0.2).
- **F5:** On the plan's grid (5-day swing-scaled rise, next 5 days, 157 cases on 91 days), the top quartile of the rise gains +5.80 % beyond drift. The other quartiles gain +0.15 %, +1.10 % and -1.34 %. The top-minus-bottom t is 1.81 and the day-clustered slope t is 1.47.
- **F6:** Over a 10-day horizon the top-quartile move roughly doubles: a 5-day rise is followed by +10.0 % beyond drift (78 cases, 45 days), against +0.09 % in the bottom quartile and -3.08 % in the third. The day-clustered slope t rises from 1.47 at 5 days to 1.59 at 10 days.
- **F7:** The timing gain is uneven across coins: ZEC +66.7 bps a coin-day (57 days) and XRP +31.4 bps (106), against BTC +10.9, ETH +11.8 and XMR -4.9.

## Ideas
- `063-01.d2.e1.e1.e1.e2.e2.e2.e1_calm-extreme-rise-convex-continuation` (from F4, F5, F6, F2): In a rising, calm market, the more a coin's 5-day rise stands out against its usual daily swing, the larger its rise beyond its normal drift over the next 10 days. The follow-through grows faster than the rise itself, so the largest swing-scaled rises carry nearly all of it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

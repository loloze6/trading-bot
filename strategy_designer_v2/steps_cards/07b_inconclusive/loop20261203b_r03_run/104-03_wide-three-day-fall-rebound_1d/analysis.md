---
line: 7.b inconclusive
backtest: 104-03_wide-three-day-fall-rebound_1d
idea tested: 104-03_wide-three-day-fall-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3664 USD
---
## Findings
- **F1:** The tested situation, a close lower than 3 days ago, does not show the idea's effect in the explore half: on the 5-day grid its cases end -1.50 % below the coin's drift (n 45, 32 days, t -0.61), and the slope on the 3-day range ratio is negative (t -0.69, Spearman -0.13). Over the whole test the same cases' unusual move is -1.82 % (t -2.30, 291 days), so step 5's slope t of +1.28 sits on cases whose forecast-weighted mean is below 0 (-0.16 %).
- **F2:** Within the falling-close cases the rise is not graded by the range ratio. By quartile of the ratio (0.90, 1.39, 1.77, 2.47) the excess 5-day returns are +2.9 %, -5.9 %, -4.4 % and -1.0 %, which is not monotonic. The fall-side slope t is negative or near zero on all five grid offsets (-0.69, +0.14, -1.14, +0.01, -1.23).
- **F3:** The effect the brief claims shows on the other side, a close higher than 3 days ago. On grid 0 these cases end +3.60 % above drift (n 56, 34 days, t 1.54), with a slope t of +1.61 and a Spearman of +0.38. The slope is positive on 4 of 5 grid offsets (t +1.61, +2.10, +0.55, +2.11, against -1.36), with a mean excess of +0.8 % to +3.6 % on every offset.
- **F4:** On the rising-close side the rise is graded by the multi-day range. The excess 5-day return by ratio quartile (1.02, 1.39, 1.72, 3.16) is -2.6 %, +5.7 %, -0.4 % and +8.7 %, so the widest quartile is 11.3 points above the narrowest. The wide half beats the narrow half in 3 of 4 windows (w14, w15, w17); in w16, which holds 30 of the 56 cases, both halves rose (+12.3 % narrow, +6.6 % wide).
- **F5:** The multi-day stretch carries what the single day's range does not. Fitted together on the rising-close cases, the 3-day ratio keeps a slope of +0.044 (t 1.24), while the latest day's own range ratio turns negative (-0.027, t -0.45). The two ratios correlate at 0.84.
- **F6:** The result is also thin because only 4 of the 12 named coins ran (ETH, XMR, XRP and ADA, in 1 to 11 windows each). The book is in the regime on 15 % of the coins' days. At the 5-day horizon the regime gives 101 grid cases, 51 days, in the explore half.

## Ideas
- `104-03.b1_wide-three-day-rise-continues` (from F1, F2, F3, F4, F5): In a rising, agitated market, when a coin's close is higher than it was 3 days ago, the wider its high-to-low range over those 3 days against its average daily range over the past 20 days, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.b inconclusive
backtest: 104-01.b1.b1_signed-three-day-range-stretch_1d
idea tested: 104-01.b1.b1_signed-three-day-range-stretch
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.2468 USD
---
## Findings
- **F1:** Step 5's result points the way the idea predicts but falls short of the bar: the slope of the 5-day excess return on the forecast is +0.0020 with day-clustered t 1.84, on 444 cases with forecast > 0 spread over 210 days. The idea's size is +0.98 % per case (t 1.38, 404 days, 0.095 of the usual move), so the effect is of the usual size for a real idea but too uncertain for this sample.
- **F2:** On the explore half (in-regime, 5-day grid), the gain comes mostly from the sign of the 3-day return and hardly from the width of the stretch. Up-closed cases have a mean excess of +1.51 % (t 1.56, 161 cases) against −0.55 % for down-closed ones (t −0.53, 136). Within up-closed cases the stretch's slope is −0.0054 (t −0.51), and the four stretch quartiles give +0.98 %, +1.53 %, +3.12 % and +0.72 %, which do not rise steadily.
- **F3:** The up-closed gain is uneven across periods and coins. Window w16 alone has +5.02 % on 53 of the 161 up-closed cases, while most other windows are negative (w15 −3.76 %, w17 −3.41 %, w11 −1.48 %). By coin, ZEC has +5.05 % (19 cases) and BTC +1.68 % (74), against ATOM −4.69 % (17) and ETH −0.57 % (37).
- **F4:** The three-day stretch carries information beyond the latest day's range. Regressing the 5-day excess return on both, the stretch's coefficient is +0.028 (t 2.09) and the single-day range's is −0.045 (t −2.47), on 297 cases. Taken alone, neither is significant (stretch t 0.19, one-day range t −1.33).
- **F5:** The width effect within up-closed stretches shows more at 10 days than at 5: the stretch's slope is +0.049 (t 2.11, 77 cases) against −0.0054 (t −0.51) at 5 days. The signed forecast's slope is positive at every horizon (t 2.51 at 1 day on 1,530 cases, 1.57 at 3, 1.07 at 5, 1.71 at 10).

## Ideas
- `104-01.b1.b1.b1_signed-stretch-more-coins` (from F1, F3, F5): In a rising, agitated market, the wider a coin's high-to-low range over the last 3 days, measured against its average daily range over the past 20 days and taken with the sign of its 3-day return (a wide stretch that closed up counting high, a wide stretch that closed down counting low), the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

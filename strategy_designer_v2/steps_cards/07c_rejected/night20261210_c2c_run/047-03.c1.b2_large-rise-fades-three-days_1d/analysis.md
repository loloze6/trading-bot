---
line: 7.c no effect
backtest: 047-03.c1.b2_large-rise-fades-three-days_1d
idea tested: 047-03.c1.b2_large-rise-fades-three-days
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3924 USD
---
## Findings
- **F1:** In falling agitated markets, up days were followed by further rises, not falls. Over 3 days the short side lost beyond drift in every close-location bin of the up day: -2.03 % (t -1.75, 15 cases) when it closed in the low half, -2.79 % (t -1.98, 22) mid, and -1.74 % (t -1.53, 30) near the high. The largest-rise quintile (mean rise +7.0 %) was followed by +1.60 % beyond drift (t 1.08, 22 cases).
- **F2:** The rise after up days held on every coin seen in the regime: over 3 days ATOM +3.03 % (t 1.71, 11 cases), BTC +1.60 % (t 1.42, 28), XMR +2.09 % (t 1.37, 15) and ZEC +2.64 % (t 1.44, 13). By year it held in 2018 (+6.17 %, 3 cases), 2020 (+5.16 %, t 2.70, 12) and 2021 (+1.74 %, t 1.85, 38). Only 2019 was flat (-0.18 %, t -0.16, 14).
- **F3:** The fade does not grow with the size of the rise. The slope of the 3-day unusual move on the day's return is +0.139 (t 1.12, 119 cases), the wrong sign for a fade. At 1 day the slope is -0.064 (t -1.20, 362 cases).
- **F4:** No shape of the up day turns the short side positive:
- **F5:** The regime itself drifted up beyond the coins' normal drift at every horizon, which is what sank the short book:
- **F6:** The only reversal in the data is on the falling side, a long rebound outside this research's short side. The largest-fall quintile (mean -5.0 %) was followed by +1.50 % the next day (t 2.82, 70 cases). Wide down days were followed by +1.51 % the next day (short side -1.51 %, t -2.67, 51 cases).
- **F7:** Step 5 measured the idea's size at -0.80 % per case beyond drift (t -1.67, 327 days, 667 cases) and -1.15 % in total, against a 0.31 % cost per trade. The book's Sharpe was -0.99 and its yearly return -37.4 %.

## Ideas
- No ideas: In falling agitated markets every short-side version of the theme loses: rises of every size, shape, coin, year and horizon from 1 to 10 days were followed by further rises (F1–F5), and the only reversal is the long-side rebound after large falls (F6), outside this research's short side, so the theme's effect for short positions is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 087-03_down-day-near-month-high_1d
idea tested: 087-03_down-day-near-month-high
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3928 USD
---
## Findings
- **F1:** In falling agitated bars on the 3-day grid, the coin rose more than its normal drift. The mean drift-adjusted 3-day return was +1.29 % over 120 cases. Every coin was positive: ATOM +1.56 % (17), BTC +0.91 % (56), XMR +1.74 % (26), ZEC +1.50 % (21). The 1-day result was +0.43 % (t 1.96, 363 cases) and the 5-day result was +2.25 % (t 2.03, 72 cases). A short side fights this drift in the regime.
- **F2:** Nearness to the 30-day closing high has no gradient toward falls. The Spearman correlation with the 3-day adjusted return is -0.04 (p 0.66). The top fifth (within 3 % of the high) was +0.64 % and the bottom fifth (25 to 43 % below) was +3.69 %. At 1 day the correlation is -0.01 (p 0.88) and at 5 days -0.01 (p 0.93). This matches step 5's slope t of -0.57.
- **F3:** Splitting by the day's direction does not rescue the theory. On down days, nearness thirds gave +0.56 %, -0.19 % and +0.18 % (12 to 19 cases each). On up days the nearest third gave +2.61 %, not a fall.
- **F4:** None of the other angles gave a short-side pattern that stands out. On the 3-day grid I checked:
- **F5:** The book's losses do not trace to a situation the idea misses. The worst decile of daily position P&L (-2.94 %) came on days with a 1-day return of -1.39 % and nearness -9.0 %. The best decile (+2.40 %) came on days with -0.27 % and -8.7 %. The two look alike, so they are noise around an adverse drift.
- **F6:** Even an unrestricted short in this regime would face the drift itself. The tested idea's total move was -0.78 % per case against a 0.31 % cost per trade. The regime's adjusted moves (F1) run upward.

## Ideas
- No ideas: Over about 20 angles (nearness to the 30-day and 10-day highs, past returns, body, range, wick, volume, volatility, streaks and weekday, at 1, 3 and 5 days), no short-side pattern in falling agitated markets stood out from chance. The one consistent feature is an upward adjusted drift (F1), which is off this research's short side, and the long rebound in this regime is already held by five strategies on the regime map.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

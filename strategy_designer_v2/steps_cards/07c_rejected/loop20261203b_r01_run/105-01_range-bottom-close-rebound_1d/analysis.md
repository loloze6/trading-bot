---
line: 7.c no effect
backtest: 105-01_range-bottom-close-rebound_1d
idea tested: 105-01_range-bottom-close-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4040 USD
---
## Findings
- **F1:** The test missed because of its range length and horizon, not because the rebound is absent: inside choppy agitated bars, the close's place in its 5-day high-to-low range predicts the next day's excess return (clustered slope on minus the 5-day position 0.028, t 2.33, 746 cases on 471 days), while the plan's 20-day range shows almost nothing at the same horizon (t 0.65, 684 cases) or at the plan's 3 days (t 0.27, 225 cases).
- **F2:** The 5-day effect is graded at one day: the bottom fifth of the 5-day range is followed by +1.82 % excess (+2.15 % total, 150 cases), the middle fifths by -0.06 % to +0.89 %, and the top fifth by -1.04 % excess (-0.73 % total, 149 cases).
- **F3:** The effect fades as the horizon grows: on minus the 5-day position the t is 2.33 at 1 day, 1.93 at 2 days (bottom fifth +3.08 % excess, top fifth -1.25 %, about 75 cases each) and 1.42 at 3 days. The 10-day range gives t 1.73, 1.83 and 1.68 at 1, 2 and 3 days. With the 20-day range, the 10-day horizon falls apart into bins of 7 to 17 cases with no order.
- **F4:** The one-day rebound from the lower half of the 5-day range is broad. Its excess is positive in all five years (+0.18 % to +1.29 %) and on 5 of 6 coins (BTC +0.91 %, ETH +1.05 %, LTC +0.68 %, XMR +2.11 %, ZEC +0.88 %). The exception is XRP at -0.38 % on 54 cases.
- **F5:** The rebound is large against the cost of a trade. The lower-half 5-day cases (354) earn +0.83 % excess and +1.16 % total over one day, against a usual one-day move of 5.94 %. That is a strength of 0.15, and the total move is about 4 times the 0.27 % cost of a trade.
- **F6:** Outside choppy agitated bars the market does the opposite. Closes high in the 20-day range keep rising: the top fifth gains +1.43 % excess over 3 days (t 2.90, 444 cases) and +3.33 % over 5 days (t 3.68). The clustered slope on minus the 20-day position is negative (t -2.24 at 3 days, 1874 cases). This is the regime contrast the brief predicted.
- **F7:** The one-day return alone points the same way inside the regime (slope on minus the last day's return 0.158, t 2.58, 762 cases). So the rebound follows a short, recent slide, not a deep position in a month-long band.

## Ideas
- `105-01.c1_five-day-range-bottom-bounce` (from F1, F2, F4, F5, F7): In a choppy, agitated market, the lower a coin's daily close sits within its 5-day high-to-low range, the larger its rise over the next day; a close pinned at the 5-day range's bottom is followed by the largest rise, and a close near its top by the smallest.
- `105-01.c2_ten-day-range-bottom-rebound` (from F1, F3, F5): In a choppy, agitated market, the lower a coin's daily close sits within its 10-day high-to-low range, the larger its rise over the next 2 days; a close pinned at the 10-day range's bottom is followed by the largest rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 133-03.g1_choppy-market-fall-rebounds_1d
idea tested: 133-03.g1_choppy-market-fall-rebounds
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6397 USD
---
## Findings
- **F1:** In a choppy market, where a day closes within its high-low range predicts the next day: per unit of close location, the next-day return beyond the coin's mean falls by 1.41 % (t -2.28, cases of one day together, 2362 coin-days); the slope has the same sign in both halves (w1-9: -1.45 %, t -1.94, 626 cases; w10-18: -1.43 %, t -1.73, 1736 cases).
- **F2:** Days in a choppy market that close in the top fifth of their range are followed by -0.61 % beyond the coin's mean the next day (t -2.04, 499 cases on 318 days), against +0.49 % after a close in the bottom fifth (t 1.85, 431 cases). The same slope holds in a falling market (-0.94 %, t -2.03, 3113 cases) but not in a rising one (-0.61 %, t -0.85).
- **F3:** In a choppy calm market, a close in the top fifth of the range is followed over the next 3 days by -1.75 % beyond the coin's normal drift (t -2.20, 63 non-overlapping cases on 45 days), against -1.14 % (t -0.83) when choppy agitated.
- **F4:** In a choppy market the rebound is concentrated in deep falls. After a fall of more than 2 usual 20-day daily moves, the next day returns +2.81 % beyond the coin's mean (t 2.04, 62 cases on 38 days); after 1 to 2 moves, +1.07 % (t 1.88, 209 cases); after 0.3 to 1 move, -0.02 % (t 0.37, 492 cases). The down-day slope on fall depth is +1.71 % per usual move in w1-9 (t 3.31, 310 cases) and +1.45 % in w10-18 (t 1.76, 757 cases).
- **F5:** The tested book trades every down day of its regime, so its total move per case is +0.24 %, 0.9 times the 0.28 % cost of a trade, and its unusual move is +0.08 % (t 0.43). Falls beyond one usual move carry +1.1 % to +2.8 % per case (F4), several times that cost.
- **F6:** The brief's own signal shows no forecast. Sorted into quintiles of the 30-day lag-1 autocorrelation times the sign of the day's return, the next-day return beyond the coin's mean runs from -0.00 % (t 0.63, 1673 cases) in the lowest quintile to +0.32 % (t 0.47, 1672 cases) in the highest.
- **F7:** In a rising market, a 5-day fall of more than 1.5 usual moves is followed by +3.07 % the next day (t 2.73, 107 cases on 78 days; w1-9 +2.65 % t 1.53, w10-18 +3.30 % t 2.27). This repeats rising-market dip and shock ideas the regime map already holds, so I write no idea on it.
- **F8:** By weekday, no cell in any trend reaches |t| 1.3; the largest is choppy Tuesdays at +0.90 % (t 1.11, 328 cases).

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-03.g1.g1_choppy-high-close-fades` (from F1, F2): In a choppy market, a day that closes near its high is followed by a fall over the next day. The fall is larger the closer the close sits to the top of the day's high-low range.
- `133-03.g1.g2_calm-chop-high-close-fade` (from F3, F1): In a choppy, calm market, a day that closes near its high is followed by a fall over the next three days. The fall is larger the closer the close sits to the top of the day's high-low range.
- `133-03.g1.g3_choppy-deep-fall-convex-rebound` (from F4, F5): In a choppy market, a day's fall is followed by a rise over the next day that grows faster than the fall itself. The rebound grows with the square of the fall measured in the coin's usual daily move over the past 20 days, so falls of several usual moves rebound far more than small ones.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

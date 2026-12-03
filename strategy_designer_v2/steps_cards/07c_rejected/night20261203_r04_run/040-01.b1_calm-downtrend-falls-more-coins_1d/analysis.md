---
line: 7.c no effect
backtest: 040-01.b1_calm-downtrend-falls-more-coins_1d
idea tested: 040-01.b1_calm-downtrend-falls-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3778 USD
---
## Findings
- **F1:** In falling calm markets on the explore half, a 3-day fall measured raw in units of the 30-day daily swing, not re-standardised as in the plan's forecast, is followed by further decline: the short-direction excess over the coin's drift is +1.86 % over 3 days (t 2.21, 145 cases), +3.20 % over 5 days (t 2.14, 85 cases) and +0.59 % over 1 day (t 2.14, 431 cases). The plan's re-standardised forecast cases gave only +0.13 % (t 0.37, 1083 cases), and that verdict covers all 19 coins and all windows, while this exploration covers only the 5 coins of the explore half.
- **F2:** The effect grows with the horizon and with the size of the fall at 5 days: falls larger than 1 swing unit are followed by +8.2 % excess over 5 days (t 2.37, 24 cases), against +3.2 % for all falls. Over 3 days the same strong falls give +3.8 % (t 1.87, 31 cases), and over 10 days +6.9 % (t 1.75, 16 cases). This is far above the 0.32 % cost of a trade.
- **F3:** Over 3 days the effect is not graded. Across quintiles of the scaled 3-day move, the largest falls (mean -1.37 units) give +1.40 %, less than the moderate falls (-0.47 units, +2.84 %). The correlation of the excess with the scaled move among falls is only -0.03. So the plan's 3-day slope test rests on noise.
- **F4:** What follows a 3-day rise in the same regime shows nothing at any horizon: the short excess is +0.01 % over 1 day, -0.14 % over 3 days and -0.11 % over 5 days, with t between -0.2 and 0.05. The continuation is specific to falls.
- **F5:** The theme's regime contrast holds. Over 3 days after a fall, falling calm gives +1.86 % (145 cases), while falling agitated gives -1.57 % (64 cases, a rebound) and choppy agitated gives -1.76 % (70 cases). Rising markets give about 0 (-0.27 % and -0.10 %).
- **F6:** The continuation is concentrated, which makes it fragile:

## Ideas
- `040-01.b1.c1_calm-downtrend-falls-five-days` (from F1, F2, F4, F5, F6): In a falling, calm market, a coin that has fallen over the last 3 days keeps declining over the next 5 days, more so the larger that 3-day fall in units of its 30-day daily-return swing.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 064-01.g2.c2_volume-growth-fades-over-weeks_1d
idea tested: 064-01.g2.c2_volume-growth-fades-over-weeks
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4192 USD
---
## Findings
- **F1:** In rising agitated bars, the raw 30-day volume growth (log of the last 30 days' mean volume over the 30 before) points the tested idea's way. Against excess forward returns, with the day's cases counted together, its slope is -0.070 at 5 days (t_day -1.75, 121 cases on 73 days), -0.172 at 10 days (t_day -1.96, 58 cases on 36 days) and -0.312 at 20 days (t_day -2.01, 26 cases on 17 days). No horizon clears a t of 2 on a case count that can be trusted.
- **F2:** Shorter volume windows do not carry the effect. The 14-day volume change has slopes of +0.021 at 5 days (t_day 0.78, 209 cases), +0.029 at 10 days (t_day 0.45) and +0.186 at 20 days (t_day 1.68). Its 5-day quintiles run from -1.95 % (shrinking volume) to +3.27 % (growing volume) excess, the opposite of the brief. By coin its 5-day rank correlation runs from -0.09 (BTC) and -0.13 (ZEC) to +0.13 to +0.15 (ETH, XMR, XRP).
- **F3:** The 20-day realised volatility gives the strongest short-side reading. Its slope on the 20-day excess return is -3.44 (t_day -2.29, 52 cases on 32 days); at 10 days it is -1.09 (t_day -1.98, 114 cases).
- **F4:** The F3 slope is not graded and not shared by the coins, so it does not stand out from the tests run.
- **F5:** Short bets fight the regime's drift. The mean 10-day excess return over all rising agitated grid cases is +1.10 % (t 0.59, 135 cases).
- **F6:** In 4 of the 5 coins (BTC, ETH, XMR, ZEC) the 10-day excess is +1.2 %, +3.1 %, +2.6 % and 0.0 %. XRP alone is negative, at -3.8 % on 14 cases.
- **F7:** The book lost even when the coin fell. On days of the regime the book's mean daily return was negative in 7 of 12 windows. In w7 the coin averaged -2.02 % a day and the book still lost -0.26 %; in w13 the coin averaged -1.13 % and the book lost -0.36 %. The tested idea's size was an unusual move of +0.31 % per 20-day case (t 0.12, 147 days), about 1.1 times the 0.29 % cost of a trade.
- **F8:** The one pattern above a t of 2.8 is not on this research's side. The next-day return after a Sunday in the regime averages +1.40 % (t 2.85, 195 days). That is a long bet, and one weekday picked out of seven tests.

## Ideas
- No ideas: Every short-side pattern looked at in rising agitated markets stays inside what about 60 tests would throw up by chance. These were returns, z-scores, nearness to the high, range, close position, volume change over 7, 14 and 30 days, and realised volatility, at 5, 10 and 20 days, by coin, year and weekday. Volume growth (F1) is the tested idea itself with a t under 2. High volatility (F3, F4) is ungraded and changes sign by coin. The one stronger pattern (F8) is long, off this research's side.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

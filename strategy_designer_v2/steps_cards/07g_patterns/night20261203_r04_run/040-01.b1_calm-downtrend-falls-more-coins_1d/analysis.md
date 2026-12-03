---
line: 7.g patterns
backtest: 040-01.b1_calm-downtrend-falls-more-coins_1d
idea tested: 040-01.b1_calm-downtrend-falls-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3928 USD
---
## Findings
- **F1:** On the tested idea's own grid, there were 306 non-overlapping 3-day cases in falling calm markets. In the short direction, the 3-day return beat the coin's normal drift by +0.62 % (t 1.16 with the cases of one day taken together, 160 days). The total move in the short direction was −0.25 % (t −0.47). Neither can be told from 0, and both are smaller than the 0.32 % cost of one trade.
- **F2:** The scaled 3-day fall does not grade the next 3 days. By quintile of the 3-day return in units of the 30-day swing (deepest fall to largest rise), the short excess was +1.40 %, +2.84 %, +1.21 %, −1.25 % and +0.65 %. The Spearman correlation was −0.094 (p 0.13). The 1-day and 10-day scaled returns are just as flat (Spearman −0.039 and −0.010).
- **F3:** The strongest graded pattern is the age of the falling calm period, and it does not survive a day-clustered test. By age quintile (0–8 days up to 63–108 days), the short excess rose from −1.08 % to +2.87 %, with Spearman 0.203 (p 0.0004, 306 cases). But its slope has a day-clustered t of only 1.62. The age of the falling trend alone gives t 1.11.
- **F4:** The age pattern sits in two years only. It holds in 2018–2019 (windows w8, w9, w12): late-age cases earned +1.5 % to +2.6 %. It reverses in w3, w13 and w14: late-age cases lost −4.5 %, −8.2 % and −14.2 %. In 2020 early-age cases lost −1.67 % and late-age cases −9.55 %. XRP's late-age cases were −6.1 %. This is not a stable effect.
- **F5:** No other angle stood out. I checked the close's place in the day's range, the day's width in swing units, its 3-day mean, the position in the 20-day range, volume against its 30-day mean, the 30-day swing, the 20-day return and the fall from the 60-day high. Each gave a quintile curve with no monotone shape and a Spearman correlation under 0.06 in absolute value. Examples: width slope t 0.66; 60-day drawdown slope t −0.38.
- **F6:** Single cells reached t 2.5–3.7 but have no grading around them. Examples: Wednesday at t 3.06, the second 20-day-return quintile at t 3.73, the middle volume quintile at t 3.13. These are isolated cells among roughly 60 inspected, which is what chance alone produces.

## Ideas
- No ideas: In falling calm markets, every angle I examined was flat or failed once the cases of one day were taken together and the years were split. That covers the scaled fall, the day's shape, width, volume, swing, drawdown, regime age, weekday, year and coin, so no pattern stands out enough to propose; the best candidate, regime age, has a day-clustered t of 1.62 and reverses in three of eight windows.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

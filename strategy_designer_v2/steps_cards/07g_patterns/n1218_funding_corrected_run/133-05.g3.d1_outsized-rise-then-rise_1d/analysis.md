---
line: 7.g patterns
backtest: 133-05.g3.d1_outsized-rise-then-rise_1d
idea tested: 133-05.g3.d1_outsized-rise-then-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6025 USD
---
## Findings
- **F1:** The tested idea is not in the explore windows. At 5 days, cases after a rise of more than 2 usual daily moves average +14.0 % unusual, but the t is only 1.50 on 45 cases. Across the five possible grid offsets the t runs 0.79 to 1.53 and the mean +1.6 % to +14.0 %, carried by a few outliers. The verdict's own size is -0.11 % (t -0.36, 1636 days), against a cost of 0.32 % a trade.
- **F2:** Where the day closes inside its own range predicts the next day, the other way. Closes in the lowest fifth are followed by an unusual next-day move of +0.62 % (t 2.54, 1575 cases). Closes in the highest fifth are followed by -0.40 % (t -1.93, 1968 cases), and the middle fifths step in between (+0.34 %, -0.07 %, -0.33 %). The graded bet (0.5 minus the close position) times the next-day unusual move, in usual daily moves, averages +1.78 % of a usual move (t 2.69, 1811 days).
- **F3:** The close-position reversal grows with the width of the day. Against the day's range relative to its 20-day mean, the graded measure is -0.13 (t -0.19) in the narrowest third, +1.49 (t 1.83) in the middle third and +3.98 (t 2.85) in the widest third.
- **F4:** The close-position reversal is strongest in the choppy trend: +2.91 (t 2.89, 958 days), against +1.49 (t 1.47) in rising and +1.44 (t 1.40) in falling. It is the only trend where it still shows at 2 days: +4.22 (t 2.26, 479 days), against t 1.36 over all regimes. It is positive in 5 of 6 years (2017: t -0.19) and on 8 of 9 coins.
- **F5:** The 1-day scaled return also reverses the next day. Days of -2 to -1 usual moves are followed by +1.46 % (t 2.19, 767 cases); days of +1 to +2 by -0.44 % (t -1.74, 845 cases). At 5 days no bin of the 1-day or the 5-day scaled return reaches |t| 1.5.
- **F6:** High relative volume is followed by a next-day rise whichever way the day went. The top volume quintile is followed by +0.59 % (t 2.17), and the unsigned graded measure has t 2.17. Signed by the day's direction it fades to t 0.67. Given the number of angles read, it does not stand out enough, and long volume continuation is already held (122-01, 127-01).
- **F7:** No regime cell, weekday or volume angle holds at 5 days across grid offsets:

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-05.g3.d1.g1_choppy-wide-day-close-reversal` (from F2, F3, F4, F5): In a choppy market, the nearer a coin's daily close sits to the low of that day's range, and the wider that day's range against its last 20 days, the more the coin rises over the next 1 to 2 days. The nearer the close sits to the day's high on a wide day, the more the coin falls over the same 1 to 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

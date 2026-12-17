---
line: 7.c no effect
backtest: 134-03_choppy-calm-orderly-slide-continues_1d
idea tested: 134-03_choppy-calm-orderly-slide-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4175 USD
---
## Findings
- **F1:** Step 5 found no effect from the idea as tested: the short excess per case was +0.39 % (t 0.33, 161 cases on 134 days), and the larger-forecast half did 2.35 % worse than the smaller half; my evenness terciles of choppy calm 20-day falls show no grading either, with 10-day excess moves of −5.77 % (uneven), −3.17 % (middle) and −4.67 % (even), all with |t| ≤ 1.35, so how evenly the fall is spread does not order what follows.
- **F2:** The plain slide does continue in choppy calm, and more so the longer the past period it is read over: on non-overlapping grids the 10-day short excess is +4.11 % (t 1.44, 29 cases) after a 10-day fall, +4.54 % (t 1.85, 33 cases, 25 days) after a 20-day fall, and +6.19 % (t 2.39, 20 cases, 16 days) after a 30-day fall; after a 30-day fall the 14-day excess is +6.17 % (t 3.68, 8 cases).
- **F3:** The same falls in choppy agitated markets do not continue, as the brief's contrast predicts: the short excess is −1.62 % (t −0.27, 22 cases) for a 20-day fall over 10 days and −14.05 % (t −0.74) over 20 days.
- **F4:** The depth of the slide does not grade the continuation: within choppy calm falls, the slope of short excess on depth is negative in 6 of 7 lookback and horizon pairs (t from −0.55 to −1.42), and the 10-day depth terciles give −3.77 % (deep), −8.41 % (middle) and −1.44 % (shallow).
- **F5:** In choppy calm, coins after a 20-day fall do worse over 10 days than coins after a 20-day rise (short excess +4.54 % against +1.11 %, Welch t 1.18), and the continuation comes from LTC (+3.93 %, t 2.01, 16 cases), XMR (+12.17 %, 5 cases) and ETH (+10.96 %, 4 cases), not from XRP (−0.14 %) or DOGE (−8.44 %, 2 cases).
- **F6:** The step-5 test missed this move because its cases were jumps of a 60-day-standardised evenness score, not the slide itself; the slide's own move (+4.5 % per 10 days) would be about 14 times the 0.33 % cost of a trade, against the tested cases' total move of −0.51 %.

## Ideas
- `134-03.c1_choppy-calm-month-long-slide-continues` (from F2, F3, F4, F6): In a choppy, calm market, a coin whose close has fallen over the past 30 days keeps falling over the next 14 days, and the more of those 30 days its close spent below its level at their start, the larger the further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

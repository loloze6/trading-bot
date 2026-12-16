---
line: 7.b inconclusive
backtest: 129-01_calm-uptrend-thin-up-day-fades_1d
idea tested: 129-01_calm-uptrend-thin-up-day-fades
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4268 USD
---
## Findings
- **F1:** Step 5's main measure points the way the idea predicts but falls short of the bar: +0.75 % short-direction excess per case over 5 days, t 1.65, 441 cases on 299 days. The slope on |forecast| is positive (0.00086). The test is on 12 of the 19 coins the data holds, so it is too weak for this sample rather than wrong in sign.
- **F2:** The effect is too small to show at this size. On the explore half, the forecast's own bets (first in each 5-day cell) give +0.52 % at 5 days (t 0.65, 127 cases, 97 days) and +0.47 % at 1 day (t 1.64, 236 cases). Every horizon from 1 to 10 days is positive, at strengths of 0.02 to 0.08 of a usual move. That is the typical size of a real idea, about 0.05, and needs many more cases than one coin-set provides.
- **F3:** The grading the idea claims is present. Across all rising-calm up days at 3 days, the lightest-volume fifth (volume 0.17 to 0.51 of its 30-day mean) is followed by a +1.79 % short excess (t 2.01, 51 cases, 43 days). The middle fifths give -0.49 % to +0.09 %. At 5 days, the lightest fifth gives +2.12 % (t 1.47, 34 cases) and the heaviest fifth gives -3.61 % (a rise). Inside thin days, lighter volume goes with a larger fall (Spearman rho -0.155, p 0.075, 134 cases).
- **F4:** The effect is mixed across coins, which is why the pooled t stays under 2. At 5 days on thin up days:
- **F5:** Heavy-volume up days in the same regime are followed by rises beyond drift: thick 5-day excess -0.62 % (t -0.48) and 7-day -2.05 % (t -1.03). Thin minus thick at 5 days has Welch t 0.57. This sits on the side the brief's contrast predicts but is not separable here, which again points to too few cases rather than a wrong sign.

## Ideas
- `129-01.b1_thin-up-day-fade-wider` (from F1, F2, F3, F4): In a rising calm market, an up day traded on lighter volume than the coin's own 30-day average volume is followed by a fall over the next 5 days, and the lighter that day's volume against the average, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

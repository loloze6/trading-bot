---
line: 7.b inconclusive
backtest: 058-03.g1.b1.b2_calm-downtrend-falls-continue_1d
idea tested: 058-03.g1.b1.b2_calm-downtrend-falls-continue
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5769 USD
---
## Findings
- **F1:** The test's own result points the way the idea predicts but stays short of the bar: slope t +1.18 on 1027 grid cases over 375 days. Its size is tiny: an unusual move of +0.09 % per 3-day case (t 0.25, 498 days), 0.013 of the coin's usual 8.36 % move. The total move of -0.09 % is 0.3 times the 0.32 % cost of a trade, so a larger sample of the same move could not make a book pay.
- **F2:** The test already used every coin and every fold the data holds (19 coins, folds A to D, daily bars). A same-idea-on test has no more data to draw on.
- **F3:** The effect is carried by one year. On the explore half at 3 days, leaving 2018 out turns the slope t from +1.58 into -0.69 (68 cases); at 5 days, from +2.36 into +0.01 (43 cases). Leaving out window w9 alone drops it to +0.11 at 3 days. The other years go against it: 2019 has t -0.60, 2020 has t -1.09.
- **F4:** No horizon carries the effect consistently in falling calm markets. Read on the 5-day return, the slope t is +2.53 at 2 days, +1.58 at 3, +0.52 at 4, +2.36 at 5, +0.24 at 6 and -0.42 at 10. Longer past falls show no gradient at all: the 10-day return gives t -0.01 to 0.59, and the 20-day return gives t -0.53 to 0.05, at 3 to 7 days.
- **F5:** The brief's volume condition reads against itself. At 3 days, the quietest volume tercile has the opposite slope (t -2.38, 45 cases), while the middle tercile has t +3.39 and the heaviest t +1.22. At 5 days the quiet and heavy terciles are alike (t +1.98 and +1.89). Deep falls on quiet volume therefore do not carry on more than deep falls on heavy volume.
- **F6:** The gradient sits only in the deepest fifth of 5-day falls. Their 3-day excess is -3.7 %, against -1.5 %, -1.7 %, +1.2 % and -1.2 % for the shallower quintiles. Leaving out the deepest 10 % still leaves only t +1.72 at 3 days and +1.31 at 5 days, so no clean part of the data holds the effect.

## Ideas
- No ideas: The theme's effect is not in the data. The continuation of calm-downtrend falls rests on a single year (F3), shows on no stable horizon or lookback (F4), runs against the brief's volume claim (F5), and is too small to cover a trade's cost (F1). No amended idea on the theme has a part of the data where it clearly shows, and no further data is available for the idea as tested (F2).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

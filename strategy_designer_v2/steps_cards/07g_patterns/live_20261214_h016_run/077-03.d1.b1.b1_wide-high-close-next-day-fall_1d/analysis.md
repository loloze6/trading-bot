---
line: 7.g patterns
backtest: 077-03.d1.b1.b1_wide-high-close-next-day-fall_1d
idea tested: 077-03.d1.b1.b1_wide-high-close-next-day-fall
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3991 USD
---
## Findings
- **F1:** In choppy agitated markets (600 coin-days on 416 days, windows w1–w18), the coin's next-day move in the short direction, net of its normal drift, rises with the day's own close-to-close return. The Spearman rho is 0.128 (p 0.0017), the strongest of the 12 measures looked at, so it survives the many angles. By quintile of that return the short-side unusual move runs -1.84 %, -0.49 %, +0.19 %, -0.64 %, +0.93 %: a reversal of the day's move.
- **F2:** The reversal is clearer after down days than after up days. The bottom quintile of the day's return is followed by a rise 1.84 % above usual (short-side t -2.33). The top quintile is followed by a fall 0.93 % beyond usual (t 1.51). This matches the brief's "more strongly after low closes", and it is why a short-only book sees the weaker half.
- **F3:** The day's body scaled by the 30-day swing grades the next day the same way (rho 0.119, p 0.005; quintiles -1.79 % to +0.39 %). So does the close's place in the range (rho 0.094, p 0.02; top quintile +1.02 % with t 1.81, bottom quintile -1.15 % with t -2.08).
- **F4:** The day's width against the 30-day swing does not grade the next day; the brief's grading does not hold here. Its rho is -0.059 (p 0.16), and its widest quintile is followed by a short-side move of -0.82 %, against the coin. Wider days do not reverse more.
- **F5:** Several angles showed nothing that stands out:
- **F6:** The book's positions earned little before costs. On its 271 coin-days in a position in this regime, the mean gain was +0.07 % a day and the short-side unusual move +0.14 %. That is far under the 0.31 % a trade costs. The top quintile of day returns (+0.93 % unusual per case) is about 3 times that cost.

## Ideas
- `077-03.d1.b1.b1.g1_swing-scaled-up-day-fade` (from F1, F2, F3, F4, F6): In a choppy, agitated market, a day whose close-to-close rise is large against the coin's 30-day swing is followed by a fall over the next day. The fall is larger the larger that rise is in units of the swing.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

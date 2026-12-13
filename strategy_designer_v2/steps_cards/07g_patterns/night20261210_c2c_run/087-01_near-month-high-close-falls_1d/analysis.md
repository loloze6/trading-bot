---
line: 7.g patterns
backtest: 087-01_near-month-high-close-falls_1d
idea tested: 087-01_near-month-high-close-falls
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3660 USD
---
## Findings
- **F1:** In the explore half, the coins' falling agitated grid cases rose more than their normal drift: the mean excess 3-day return was +1.29 % (t 2.30, 120 non-overlapping cases; raw mean +2.00 %). Over this period a short in this regime fights the market's own move, and the regime table's +4.3 % 20-day mean for falling agitated points the same way.
- **F2:** The idea's gradient does not show in the explore half. By thirds of the gap to the 30-day closing high, near minus far is -0.27 t on grid offset 0, +0.30 on offset 1 and +0.53 on offset 2 (about 110 cases each), with Spearman -0.04. At one day it is +0.24 t on 335 coin-days, so the confirmed effect rests on the check half.
- **F3:** On the falling agitated coin-days the book was short 94.5 % of the time. It earned -0.27 % a day before costs while the coins rose +0.69 % a day (363 coin-days), so its loss is the market's rise and not missed timing.
- **F4:** No other feature separates the next 3 days strongly enough to stand out against the about 15 features, 3 grid offsets and 2 horizons examined. Volume against its 20-day mean gives t -1.28, -2.15 and +0.06 across the three offsets, and -1.16 at one day. The 5-day return gives t +1.81, +0.21 and +0.89. Weekday cells have about 17 cases each, with |t| ≤ 1.9.
- **F5:** The book's worst 5 % of days and its best 5 % follow the same situation: a 10-day rise of +11.8 % against +14.6 %, a gap to the high of -3.1 % against -4.6 %, and volume 1.06× against 1.09× its mean. The largest losses have no context of their own that a short idea could avoid.

## Ideas
- No ideas: In this half the falling agitated data is thin: 120 three-day cases, across 4 coins and 5 windows. Within it the coins rose (F1), the tested gradient is absent (F2), and none of the angles examined (the gap to the high, past returns at 1 to 20 days, volatility level and its change, range, close location, volume, weekday, the context of the book's best and worst days, at 1 and 3 days on three grid offsets) gives a short-side pattern that stands out from chance after that many looks (F4, F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

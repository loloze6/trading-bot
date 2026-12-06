---
line: 7.c no effect
backtest: 103-01.g2.d1.b1.e1_calm-chop-pullback-after-gain_1d
idea tested: 103-01.g2.d1.b1.e1_calm-chop-pullback-after-gain
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4218 USD
---
## Findings
- **F1:** The tested idea shows no effect: the plan's slope t is +0.165 on 379 situation grid bars (65 with a forecast), the unusual move is -0.01 % per 3-day case (t -0.01, 88 days, strength -0.020), and the book lost (Sharpe -0.29, Calmar -0.24); its total move of +0.22 % per case is 0.7 times the 0.32 % cost of a trade.
- **F2:** The market did the opposite of the idea in choppy calm. The higher the close sat in its 20-day high-to-low range, the larger the next 5 days' excess return: by quartile of range position (18 cases each) it was -4.5 %, -1.7 %, -1.8 % and +1.3 % (raw -3.6 % to +2.9 %), with a slope t of +1.98 on 72 non-overlapping cases.
- **F3:** That opposite effect holds on every placement of the grid: the 5-day slope t on range position is positive on all five offsets (0.50 to 1.98), and the 10-day t is positive on 8 of 10 offsets (up to 2.46, 31 to 36 cases each); it is weaker at 3 days (0.45, 1.89, 0.81).
- **F4:** The coin's own 20-day return points the same way in choppy calm. Its 10-day slope t is positive on all ten offsets (0.20 to 2.46), and its 3-day and 5-day t are positive on every offset (0.33 to 1.56).
- **F5:** Inside the tested situation alone (a 20-day gain), range position has an unstable sign. Its 5-day t by offset is +0.41, -2.95, -2.57, +0.30 and -1.43 on about 40 cases each, and its 3-day t is -1.49, -0.75 and -1.12, so the pullback reading cannot be told apart from noise.
- **F6:** The brief's wide-day theme is absent too. In choppy calm, the 3-day excess by quartile of the day's range against the usual range is -0.3 %, -0.6 %, -2.3 % and +0.7 %, with a slope t of 0.15 on 120 cases. The 5-day slope t is 0.07 after down days and 0.35 after up days, and the 5-day excess by tercile is -2.1 %, -2.7 % and -0.3 %.
- **F7:** Choppy calm is a weak market for longs here, and the high-in-range effect is not specific to it:

## Ideas
- `103-01.g2.d1.b1.e1.c1_calm-chop-range-top-continues` (from F2, F3, F5, F7): In a choppy, calm market, the higher a coin's close sits inside its 20-day high-to-low range, the larger its rise over the next 5 days.
- `103-01.g2.d1.b1.e1.c2_calm-chop-monthly-gain-persists` (from F4, F2, F7): In a choppy, calm market, the larger a coin's 20-day return, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 094-01.g1_rising-agitated-quiet-bar-fade_4h
idea tested: 094-01.g1_rising-agitated-quiet-bar-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4008 USD
---
## Findings
- **F1:** In rising agitated markets the narrow bars show no lag over the next day. On non-overlapping 6-bar grid cases (1,408 cases), the narrowest fifth by range against the 14-day mean range (mean ratio 0.44) had an unusual move of -0.14 % (t -0.50), not below drift. The unusual move rose from the narrowest to the widest fifth, ending at +0.30 % (t 0.62), the opposite of the brief's grading.
- **F2:** The book's loss comes from holding a short in a rising market, not from timing. Its daily return correlates -0.81 with the coin's day return (1,366 days in a position). It averaged +2.09 % on the coin's worst fifth of days and -2.21 % on its best fifth. Its 2,391 trades lost 1.15 % gross and 1.25 % net on average, with a median length of 36 hours.
- **F3:** No other angle gives a short-side gradient that holds across the six grid offsets. A large up bar (top fifth of bar return scaled by the usual move) was followed by -0.46 %, -0.42 % and -0.05 % on three offsets, but by +0.56 %, +0.30 % and +0.32 % on the other three. Its pooled-by-day t was -1.08 over 196 days.
- **F4:** The only pattern that holds across all six offsets points long, not short. The slope of the next day's unusual move rises with nearness to the 14-day high (t 1.03 to 1.81) and with the bar's relative width (t 1.08 to 1.92) on every offset. Neither reaches t 2, and the regime map already holds this continuation on the long side in rising markets (034-01, 038-02).
- **F5:** The few readings with |t| above 2 do not grade with their situation, and they do not survive the number of angles examined (about 20 groupings). They are the second fifth of distance from the 14-day high (-0.84 %, t -2.37) next to the third fifth (+0.64 %, t 1.82), and the fourth fifth of relative volume (-1.01 %, t -2.52) next to the fifth (+0.84 %, t 2.02). The weekday, year and window splits change sign from one group to the next, for example w16 at +0.71 % (t 2.40) and w17 at -1.52 % (t -2.41).

## Ideas
- No ideas: In rising agitated markets, no short-side pattern stands out. I looked at bar range, close location, bar return, past 1-, 3-, 7- and 14-day returns, distance to the 14-day high and low, volatility level, volume, hour, weekday, year, coin, window, the book's best and worst days, and the trades. Quiet bars show no lag, and the one consistent gradient is the long-side continuation the map already holds (F1, F3–F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

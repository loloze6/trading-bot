---
line: 7.c no effect
backtest: 072-02.b1.g1_choppy-calm-deep-up-day-fade_1d
idea tested: 072-02.b1.g1_choppy-calm-deep-up-day-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4181 USD
---
## Findings
- **F1:** In choppy calm markets, up days are followed by a fall below the coin's drift, and the fall grows over two days: the mean excess return is −0.76 % over 1 day (t −2.08, 161 case-days) and −1.80 % over 2 days (t −2.71, 83 case-days, non-overlapping). Down days in the same regime show nothing: +0.005 % (t 0.02, 148 days) over 1 day and +0.57 % (t 0.75, 69 days) over 2 days. The brief's claim that the effect holds "whether up or down" fails on the down side.
- **F2:** On those up days, the lower the close sits in its 20-day low-to-high range, the larger the fall, in clean steps at both horizons. Over 1 day, the low, mid and high terciles give −1.47 % (t −1.93), −0.53 % (t −1.25) and −0.29 % (t −0.47). Over 2 days they give −2.86 % (t −1.94, 28 days), −1.83 % (t −3.07, 36 days) and −0.72 % (t −0.66, 27 days).
- **F3:** The tested grade, depth below the 20-day high in units of the 20-day daily-return standard deviation, is graded only loosely.
- **F4:** The fall after an up day is largest when the coin has been falling over the past 20 days. The lowest tercile of the 20-day return, averaging −14.4 %, gives −1.62 % over 1 day (t −2.09) and −3.48 % over 2 days (t −2.41, 28 days). The mid and high terciles give −0.88 % and −1.05 % over 2 days.
- **F5:** The deep-close fall belongs to choppy calm markets only. Over 1 day, the deepest depth quartile gives −0.86 % (t −1.46, 82 days) in choppy calm, but +0.11 % in choppy agitated, +0.61 % in falling agitated, +0.17 % in rising agitated and +0.06 % in rising calm.
- **F6:** Within choppy calm, the up-day fall over 1 day is negative on every coin and in every year:
- **F7:** The size of that day's own rise does not grade the next day. The quintiles of today's return give between −0.58 % and −0.66 % for the three upper quintiles, so the bounce's size is not what matters.

## Ideas
- `072-02.b1.g1.c1_low-in-range-up-day-fade` (from F1, F2, F5, F6): In a choppy, calm market, on a day that closed up, the lower the close sits within the coin's 20-day low-to-high range, the larger its fall over the next two days.
- `072-02.b1.g1.c2_deep-up-day-two-day-fade` (from F1, F3, F5): In a choppy, calm market, on a day that closed up, the further the close sits below the coin's 20-day high, in units of its 20-day daily-return standard deviation, the larger its fall over the next two days.
- `072-02.b1.g1.c3_bounce-after-slide-fades` (from F1, F4, F6): In a choppy, calm market, on a day that closed up, the larger the coin's fall over the past 20 days, the larger its fall over the next two days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.b inconclusive
backtest: 104-01.b1_wide-three-day-range-more-coins_1d
idea tested: 104-01.b1_wide-three-day-range-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3827 USD
---
## Findings
- **F1:** The tested slope is on the predicted side but small. On the explore half's in-regime grid (168 cases, 103 days), the 3-day range ratio gives a 5-day excess-return slope of +0.0103 with t 0.70, and the quintiles of the ratio do not rise in order (mean 5-day excess +2.5 %, +2.5 %, +1.9 %, 0.0 %, +3.2 %). This matches step 5's slope t of 1.45 and an unusual move of +0.03 % (t 0.04).
- **F2:** The 3-day direction splits the effect. Cases whose 3-day return was up are followed by a mean 5-day excess return of +5.09 %, and cases whose 3-day return was down by −1.47 % (Welch t 2.71, 89 against 79 cases).
- **F3:** The grading lives in the range taken with the sign of the 3-day move. The 5-day excess return regressed on the signed ratio (the ratio times the sign of the 3-day return) has a slope of +0.0181 with t 2.99 (168 cases, 103 days). The unsigned ratio gives t 0.70, and the 3-day return alone gives t 1.96.
- **F4:** Among down-moves, a wider range is followed by a weaker move. Down-3-day cases by tercile of the ratio show a mean 5-day excess of +3.8 %, −3.5 % and −4.3 % (ratios 0.95, 1.52 and 2.30). Among up-moves the terciles stay high and flat: +4.7 %, +6.7 % and +4.0 % (slope t 0.85). The unsigned test mixes these two opposite gradings.
- **F5:** The several-day stretch says something beyond the latest single day. With both in one regression, the 3-day ratio's slope is +0.044 (t 1.74) and the 1-day range ratio's is −0.067 (t −1.71), and the two are correlated at 0.81. The 1-day ratio alone predicts a lower next-day return (t −2.12).
- **F6:** The plain effect does not hold steady across coins or years. The slope's t by coin is −0.71 for LTC (81 cases), +1.70 for XMR, +1.15 for XRP and +0.72 for ZEC. By year it is +0.06, +0.31, −1.38, −0.05 and +1.15 from 2017 to 2021.

## Ideas
- `104-01.b1.b1_signed-three-day-range-stretch` (from F2, F3, F4, F5): In a rising, agitated market, the wider a coin's high-to-low range over the last 3 days, measured against its average daily range over the past 20 days and taken with the sign of its 3-day return (a wide stretch that closed up counting high, a wide stretch that closed down counting low), the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

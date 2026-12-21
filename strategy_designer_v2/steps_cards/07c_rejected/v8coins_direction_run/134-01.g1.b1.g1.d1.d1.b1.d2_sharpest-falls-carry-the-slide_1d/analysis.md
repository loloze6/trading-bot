---
line: 7.c no effect
backtest: 134-01.g1.b1.g1.d1.d1.b1.d2_sharpest-falls-carry-the-slide_1d
idea tested: 134-01.g1.b1.g1.d1.d1.b1.d2_sharpest-falls-carry-the-slide
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4640 USD
---
## Findings
- **F1:** The convex form the plan tested is absent: decline per unit of sharpness, sharper half minus milder half, is -0.0156 (Welch t -0.88; 81 cases on 45 days). Yet in falling calm the failed sharp fall itself is followed by a fall, recomputed with a fall of at least 2 usual daily moves and the close two days later at or below that day's close. Measured against the coin's drift, the 20-day excess is -20.2 % (13 cases on 9 days, t -2.43 with same-day cases summed), the 10-day excess is -12.2 % (15 cases, t -2.48) and the 5-day excess is -10.0 % (16 cases, t -2.81).
- **F2:** Inside falling calm the later decline grows roughly in proportion to the fall's sharpness, not faster than it. The slope of the 20-day excess on sharpness is -0.255 per usual daily move (t -3.31, 13 cases) at the 2-move cut and -0.224 (t -4.01, 17 cases) at the 1.5-move cut. The 10-day slope is -0.111 (t -3.29, 21 cases). Spearman of fall against excess is +0.56 to +0.62, so a sharper fall comes with a larger decline.
- **F3:** In falling calm the contrast the brief predicts is there. Sharp falls that rebounded have an excess of only -3.1 % over 20 days (14 cases, t -0.95) and -0.8 % over 10 days (18 cases); failed minus rebounded, Welch t is -2.56 at 20 days, -3.28 at 10 days and -3.63 at 5 days. Two-day slides with no sharp fall carry a smaller decline: -4.1 % over 20 days (45 cases, t -1.33) and -4.6 % over 10 days (79 cases, t -3.04).
- **F4:** The decline after failed sharp falls (1.5-move cut) holds in calm markets of every trend:
- **F5:** Grading by the slide's depth alone fails. At 20 days the slide terciles give deepest -11.1 %, middle -43.0 % and shallow -9.3 % (4 to 5 cases each). Grading by severity, the fall's sharpness plus the further slide below the fall day's close in usual daily moves, does work. Its Spearman with the excess is -0.48 at 10 days and -0.45 at 20 days (1.5-move cut, falling calm).
- **F6:** The falling-calm effect is concentrated on 4 coins and two years:
- **F7:** Cost is not what stops the book. It earns a Sharpe of 0.68, 0.70 above holding, but fails on Calmar (0.335 against 0.75). The idea's unusual move is +6.0 % per case over 20 bars, 19.4 times the 0.31 % cost of a trade.

## Ideas
- `134-01.g1.b1.g1.d1.d1.b1.d2.c1_failed-rebound-slide-proportional-grade` (from F1, F2, F3, F6): In a falling, calm market, after a one-day fall that is sharp against the coin's usual daily move and is not followed by a rebound within two days, the coin falls over the next twenty days, by more the sharper that fall is in usual daily moves.
- `134-01.g1.b1.g1.d1.d1.b1.d2.c2_calm-fall-and-slide-severity` (from F3, F4, F5): In a calm market, after a one-day fall that is sharp against the coin's usual daily move, the coin falls over the next ten days, by more the larger the sum of that fall and the coin's further slide below the fall day's close two days later, both in usual daily moves.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

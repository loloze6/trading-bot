---
line: 7.g patterns
backtest: 102-01_long-lower-shadow-rise_1d
idea tested: 102-01_long-lower-shadow-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4082 USD
---
## Findings
- **F1:** In choppy calm on the 3-day grid (5 coins of the explore half, w8 to w18), the lower shadow against the 20-day average range does not grade the move that follows. Its top fifth (shadow 0.43 to 2.97 ranges) has a mean excess 3-day return of -0.02 % (t -0.01, 29 cases), and its rank correlation with the excess return is -0.002 (p 0.98, 146 cases).
- **F2:** No other horizon rescues the shadow. Its top fifth's excess return is +0.88 % over 1 day (t 1.49, 91 cases), -0.23 % over 3 days (t -0.16), +2.53 % over 5 days (t 1.17, 18 cases) and 0.00 % over 10 days (t 0.00, 10 cases); every rank correlation has p ≥ 0.14.
- **F3:** Choppy calm itself holds no move to capture. All its 3-day grid cells have a mean excess return of -0.31 % (t -0.35, 183 cases on 122 days).
- **F4:** I read twelve bar features in choppy calm (both shadows, body, close location, 1-day move, 5-, 10- and 20-day returns, range width, place in the 20-day range, volatility ratio, volume). Only the 20-day return has a rank correlation with p under 0.05 (0.165, p 0.047, 146 cases), which does not survive twelve tries, and its fifths are not graded (-2.74 %, +0.85 %, -3.05 %, +3.49 %, -0.59 %).
- **F5:** The isolated large t's are not graded. The 5-day return's middle fifths have t -2.43 and -3.00, while its lowest and highest fifths are positive (+3.85 % t 1.38, +0.69 % t 0.48). The place in the 20-day range has t -2.38 in its fourth fifth only, with +1.87 % in the fifth above it.
- **F6:** No weekday stands out: in choppy calm every weekday's next-day excess return has |t| < 1.5 (n 74 to 83 per weekday).
- **F7:** The book's small edge is uneven and not graded by its forecast. Next-day excess return is +0.17 % on days in a position against -0.44 % flat (225 against 328 coin-days). Its 113 trades average +2.10 % net with 54 % winners. By quarter of entry forecast, net returns are +6.33 %, -1.38 %, +0.82 % and +2.49 %, so the strongest entries do not earn the most.
- **F8:** The result rests on a few windows. w16 shows +19.3 % mean excess on only 3 cases, while w18, with 80 of the 183 choppy calm cases, shows -1.77 %. Per coin the means range from -1.40 % (BCH) to +2.89 % (ZEC, 22 cases).

## Ideas
- No ideas: Across the shadow at four horizons, eleven other bar features, weekdays, positions, trades and windows in choppy calm (F1 to F8), no pattern stands out from chance after this many looks. The few large t's are single non-graded fifths or rest on a handful of cases, so they support no graded long idea in choppy calm, and the reading is that the theme's effect is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

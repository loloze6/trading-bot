---
line: 7.c no effect
backtest: 107-01.b1.b1_red-day-lower-shadow-rebound_1d
idea tested: 107-01.b1.b1_red-day-lower-shadow-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4419 USD
---
## Findings
- **F1:** In rising agitated days, the red-day lower shadow shows no graded rebound at any horizon: the 3-day excess return by shadow tercile on red days is -1.16 % (t -0.88, 62 cases), +0.94 % (t 0.93, 85) and +0.22 % (t 0.14, 78) from shortest to longest. Over 5 days the quartiles fall from +1.41 % (t 0.58, 42) to -2.68 % (t -0.81, 41).
- **F2:** The shadow's sign runs against the brief at longer horizons. On red rising agitated days the Spearman correlation of shadow length with excess return is +0.056 over 3 days, -0.163 over 5 days and -0.197 over 10 days. On all rising agitated days it is -0.087 over 3 days and -0.151 over 5 days. A longer lower shadow comes before a smaller rise, not a larger one.
- **F3:** The market instead rewarded the opposite candle. Green rising agitated days in the shortest-lower-shadow tercile were followed by a 3-day excess return of +3.87 % (t 3.95, 108 cases on 75 days). Green days in the longest tercile were followed by -0.42 % (t -0.40, 79).
- **F4:** The green short-shadow effect points the same way across periods and coins, though it is strongest early:
- **F5:** Grading by "drive" isolates the effect in the strongest quartile. Drive is the close above the open minus the dip below the open, against the 20-day range. Its top quartile leads the excess return at every multi-day horizon: +1.47 % over 2 days (t 2.50, 168 cases), +2.07 % over 3 days (t 1.78, 107) and +3.84 % over 5 days (t 1.84, 53). The bottom quartile gives -0.53 %, +0.53 % and +0.87 % over the same horizons. The Spearman correlation over 2 days is +0.073 (p 0.044, 752 cases).
- **F6:** The 3-day excess return of all rising agitated days is +0.59 % (t 0.97, 497 cases), so the tested signal adds nothing over simply being in the regime. Measured against what a trade costs:

## Ideas
- `107-01.b1.b1.c1_firm-close-shallow-dip` (from F3, F4, F5, F6): In a rising, agitated market, the further a day closes above its open while dipping little below its open, both against the coin's average daily range over the past 20 days, the larger the coin's rise over the next 3 days.
- `107-01.b1.b1.c2_green-day-short-shadow` (from F2, F3, F4): In a rising, agitated market, on a day that closes above its open, the shorter the day's lower shadow (from its open down to its low) against the coin's average daily range over the past 20 days, the larger the coin's rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

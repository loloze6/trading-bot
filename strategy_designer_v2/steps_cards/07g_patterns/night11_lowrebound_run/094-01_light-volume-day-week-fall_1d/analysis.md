---
line: 7.g patterns
backtest: 094-01_light-volume-day-week-fall_1d
idea tested: 094-01_light-volume-day-week-fall
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4072 USD
---
## Findings
- **F1:** The 7-day fall that the idea claims is not in the bars. On the non-overlapping 7-day grid, the excess return by quintile of log volume against the prior 30-day mean is -2.83 % for the lightest quintile (t -1.55, 178 cases on 95 days), then +2.27 %, +3.82 %, -1.40 % and +1.11 % for the heaviest. Nothing falls in order of lightness. Using a 3-day volume average instead of one day gives no pattern either (+1.13 %, -0.26 %, -2.06 %, +4.53 %, -0.32 %; all |t| < 1.4).
- **F2:** The volume effect, such as it is, lives on the next day and runs one way: heavier days are followed by higher returns. The pooled slope of excess return on log volume ratio is +0.0040 at 1 day (t 1.53, 6257 cases), +0.0060 at 2 days (t 1.02) and +0.0046 at 3 days (t 0.50). It fades as the horizon lengthens, the opposite of the brief's "builds over the week".
- **F3:** After up days, the lighter the volume, the weaker the next day. The 1-day excess return runs in order across the five volume quintiles: -0.62 % (t -1.89, 587 cases on 330 days), -0.59 % (t -2.17, 606 on 379), -0.37 % (t -1.14), -0.15 % (t -0.49), then +0.33 % for the heaviest (t 0.79).
- **F4:** After down days, volume weight matters only at the heavy end. The heaviest-volume quintile is followed by +1.21 % the next day (t 2.36, 558 cases on 304 days), and the other four quintiles are flat (-0.28 % to +0.31 %, all |t| < 0.9). This heavy-volume fall rebound is already held on the map (064-01, falling agitated heavy volume fall rebound; the agitated fall-rebound family).
- **F5:** The book's -100 % yearly return is a DOGE sizing accident, not the idea. In w14, DOGE's allocation reached 2.78, its book value fell to -204, and one bar's book return was +921 %. DOGE's mean daily book return is -2.31 % with a 38.4 % daily standard deviation, while the other ten coins' mean daily book returns lie between -0.29 % and +0.23 %.
- **F6:** The rest of the book is mostly a short against a rising market. Its daily returns correlate -0.20 with the coin's. It loses in the windows where the coins rise most, for example w16 (book -0.54 %/day, coin +2.25 %/day) and w5 (book -0.28 %/day, coin +1.39 %/day), and earns only in falling windows, for example w8 (+0.29 % vs -0.48 %) and w9 (+0.28 % vs -0.77 %).
- **F7:** The other angles I examined show nothing that stands out once I account for how many I looked at:

## Ideas
- `094-01.g1_light-volume-rise-fades` (from F3, F2, F1): The lighter an up day's volume against the coin's average daily volume over the past 30 days, the lower the coin's return over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

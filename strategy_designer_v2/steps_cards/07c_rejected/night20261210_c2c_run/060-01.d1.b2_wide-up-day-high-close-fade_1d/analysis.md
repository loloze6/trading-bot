---
line: 7.c no effect
backtest: 060-01.d1.b2_wide-up-day-high-close-fade_1d
idea tested: 060-01.d1.b2_wide-up-day-high-close-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4122 USD
---
## Findings
- **F1:** In falling agitated markets, wide up-days (range at least twice the 20-day daily swing) were followed by a rise, not a fall, against the coin's normal drift: +1.46 % over the next day (t 3.01, 36 non-overlapping cases, 72 % of them up) and +3.08 % over the next two days (t 3.46, 19 cases, 84 % up). The fade the idea bets on points the other way in the explore half.
- **F2:** The nearer the close to the high, the larger that next-day rise, which is the opposite of the idea's grading. On falling agitated wide up-days the excess next-day move was +1.78 % for closes in the top fifth of the range (t 2.61, 17 cases), +1.53 % for 0.6-0.8 (t 1.47, 9 cases) and -0.13 % for mid-range closes (4 cases). The rank correlation of close location with the next day was +0.12 (63 days, p 0.36).
- **F3:** This continuation is specific to falling agitated markets. Wide up-days closing in the upper part of the range were followed by +1.69 % there (t 3.01, 26 cases). Elsewhere they were followed by roughly zero or slightly lower: falling calm +0.37 % (t 0.55, 65), rising agitated -0.07 % (t -0.14, 156), choppy agitated -0.84 % (t -0.85, 35).
- **F4:** The continuation sits on few cases from one period. 28 of the 36 falling agitated wide up-days fall in 2021 (+1.88 %, t 3.14). The four coins all show a positive mean (ATOM +3.3 %, BTC +1.1 %, XMR +1.1 %, ZEC +0.8 %), but no coin has a t above 2. The full test, check half and other coins included, found the short's excess gain at +0.14 % (t 0.24, 152 days), so the rise does not carry over to the windows not shown.
- **F5:** The short side finds nothing to stand on anywhere in the theme's situation:

## Ideas
- No ideas: The theme's effect is not in the data. A falling agitated coin's wide, high-closing up-day was followed by a further rise (F1, F2, F3), and the short-only box admits no idea that bets on it. No graded short in the theme's situation shows a next move its way that could be told from noise or that covers a 0.31 % trade (F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

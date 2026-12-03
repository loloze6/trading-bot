---
line: 7.b inconclusive
backtest: 097-03.b1_swing-jump-decline-more-coins_1d
idea tested: 097-03.b1_swing-jump-decline-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4075 USD
---
## Findings
- **F1:** The idea's grading does not appear. On the plan's own short bets over 10 days (explore half: 85 cases on 75 days), the smallest third of |forecast| has the largest unusual move, +6.19 % (t 1.84). The middle third has +1.38 % (t 0.32) and the largest third +1.59 % (t 0.38). This matches step 5's failed supporting check, where the upper half minus the lower half is −0.73 %. So the positive mean with t 1.74 comes from the weakest swing jumps, not from the strongest.
- **F2:** The brief's own grading by the depth of the 3-day fall does not appear either. Across every 3-day fall in rising agitated bars over 10 days (119 cases, 93 days), the deepest quarter has an unusual short-side move of −3.87 % (t −1.16), against +3.49 % (t 1.57) for the second quarter and −3.70 % for the shallowest. The correlation of depth with the move is 0.02 at 10 days and between −0.004 and 0.07 at 3, 5 and 20 days.
- **F3:** No horizon shows the brief's effect on these falls. The unusual short-side move is +0.30 % (t 0.35) at 3 days, +0.35 % (t 0.29) at 5 days, −0.78 % (t −0.39) at 10 days and −4.59 % (t −0.81) at 20 days. On the plan's bets it is −0.16 % (t −0.10) at 5 days and −1.12 % (t −0.19) at 20 days. Only the 10-day horizon is positive, at +3.04 % (t 1.25).
- **F4:** The effect changes sign across periods and coins, with no part of the data where it holds clearly.
- **F5:** The one split that leans in the idea's direction is too weak to define a part of the data. When the coin's 20-day rise was in the lowest third, the 10-day move is +5.57 % (t 1.29, 23 cases). In the highest third it is −3.76 % (t −0.92). Neither t is near 2.
- **F6:** The test already used every coin and fold the data offers (19 coins, folds A to D, daily bars), so more data cannot raise the t of 1.74.
- **F7:** The book loses even though the measured move covers costs. The total move per case is +0.72 %, about 2.5 times the 0.29 % cost of a trade. Yet the book's Sharpe is −0.54, the yearly return is −20.4 % over 4.4 years, and it earns −8.38 bps a day on the days it holds a position.

## Ideas
- No ideas: The theme's effect is not in the data. The tested idea already uses all the available data (F6), and the effect does not grow with the swing jump (F1) or with the depth of the fall (F2). It does not show at any other horizon (F3), and it changes sign between windows, years and coins without a clear part where it holds (F4, F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

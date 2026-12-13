---
line: 7.b inconclusive
backtest: 047-03.c1.b1_rally-near-high-fade-more-coins_1d
idea tested: 047-03.c1.b1_rally-near-high-fade-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3885 USD
---
## Findings
- **F1:** Step 5's main measure is on the idea's side but weak, and its supporting check fails. The slope of the 3-day excess return on the forecast is 0.000876 with a day-clustered t of +1.07 (448 cases, 178 days). The mean excess 3-day return in the short direction is -0.06 %, so the shorts lost on average. The size is an unusual move of -0.30 % (t -0.63, 321 days) against a cost of 0.31 % a trade.
- **F2:** In the explore half, up days in falling agitated markets were followed on average by a rise over 3 days, not a fall. The mean excess 3-day return was positive in all five distance-to-high quintiles: +1.7 %, +3.3 %, +2.4 %, +1.2 % and +4.3 %, from nearest the 30-day high to farthest (12 grid cases each, 60 in all, 31 days).
- **F3:** The grading the test picked up is only that rallies far from the high rose more. The correlation of distance below the 30-day high with the 3-day excess return is r = 0.199 (p = 0.127, n = 60). Even the rallies sitting at the high (distance 0) rose afterwards: +1.7 %, t 1.14. Closeness to the high reduces the next rise; it never turns it into the fall a short needs.
- **F4:** The one-day reversal the brief claims is absent, in both directions:
- **F5:** No coin or year shows the short side working:
- **F6:** The test already used every fold (A to D) on all 19 coins, so no more data is available to sharpen a t of +1.07.

## Ideas
- No ideas: The theme's effect is not in the data. In falling agitated markets, up days of every size and every distance to the 30-day high were followed by rises, not falls (F2, F3, F5), and the one-day two-way reversal is absent (F4). No part of the data shows a short to write an amended idea for, and no more data is available to retest the idea unchanged (F6).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

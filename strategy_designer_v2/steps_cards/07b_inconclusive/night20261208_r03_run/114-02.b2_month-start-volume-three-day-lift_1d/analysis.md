---
line: 7.b inconclusive
backtest: 114-02.b2_month-start-volume-three-day-lift_1d
idea tested: 114-02.b2_month-start-volume-three-day-lift
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5123 USD
---
## Findings
- **F1:** Step 5's slope is on the side the idea predicts, but short of the bar: 0.0092 with a date-clustered t of 1.76 over 924 first-of-month cases on 124 dates, and the position-weighted excess check is positive (+0.69 %), so the idea fails only on the strength of the evidence.
- **F2:** In the explore half, the 3-day excess return climbs steadily across the quartiles of the same-weekday volume ratio: q1 −2.03 %, q2 −0.10 %, q3 +1.67 %, q4 +3.02 % (68 cases each). The grading the idea claims is there.
- **F3:** The slope rests on its heaviest days. On the raw ratio it reaches t 3.81 (272 cases, 68 dates), but without the top 5 % of ratios it falls to t 1.75 (258 cases). On the log of the ratio it holds at t 2.32, and at 5 days it reaches t 2.55, so a few very heavy first days carry much of the effect and the test is short of independent dates.
- **F4:** The effect is uneven across coins and trend states, which adds noise rather than locating it. The ratio-to-return correlation is 0.90 on DOGE (16 cases), 0.69 on FIL (8) and 0.38 on ADA (32), but about 0 on ETH (−0.04, 68), XMR (−0.06, 52) and BCH (−0.08, 44). By trend it is 0.32 in rising markets (130 cases) against 0.04 in choppy (61) and 0.12 in falling (77). No subgroup holds enough cases on its own to justify narrowing the idea.
- **F5:** The move per case is large enough to trade. The unusual move is +0.72 % per case (strength 0.076 of a usual 9.00 % 3-day move) and the total move +1.08 %, which is 2.1 and 3.2 times the 0.34 % cost of a trade. However, its t by day is only 1.00 over 123 days, so the case is short of dates, not short of size.
- **F6:** The test used only part of the available history. In the explore half it saw 272 first-of-month cases on just 68 dates; the coins with full folds A to D (BTC, LTC, XRP, ZEC) were not tested, and neither were the newer coins of fold D (SOL, LINK, UNI, AAVE, INJ, NEAR, SUI, TAO, ONDO). Adding them would add first-of-month cases on every date.

## Ideas
- `114-02.b2.b1_month-start-volume-lift-wider` (from F1, F2, F3, F5, F6): At the close of the first day of a calendar month, the more that day's volume exceeds the coin's usual volume for the same weekday over the past 12 weeks, the more the coin's price rises over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.b inconclusive
backtest: 063-01.d2.e1.e1.e2.e2_raw-swing-rise-ten-days_1d
idea tested: 063-01.d2.e1.e1.e2.e2_raw-swing-rise-ten-days
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.2340 USD
---
## Findings
- **F1:** Step 5's main measure is on the predicted side but short of the bar: the slope of the 10-day unusual move on the forecast is +0.0031 with a day-clustered t of 1.72 (326 cases on 219 days). In the explore half, the simple slope of the 10-day unusual move on the raw swing-scaled rise is +0.054 with t 2.40 (97 cases), so the graded relation points the way the idea says.
- **F2:** The timing half of the idea fails, and on the other side: the unusual move from bar 3 to bar 10 is 0.92 points below the move over bars 0 to 3. In the top quintile of rises (1.31 to 4.15 swings), the excess move is already +3.5 % after 1 day and +5.6 % after 3 days, then +8.6 % at 10 days. In that group the continuation starts at once, not after the first few days.
- **F3:** The grading comes mostly from the ends of the range. The smallest rises (quintile 0, under 0.28 swings) underperform by −5.9 % over 10 days (t −3.08, 20 cases). The largest rises (quintile 4) outperform by +8.6 % (t 1.44) and by +12.1 % over 20 days (t 1.83). The middle quintiles sit near zero (−2.0 %, +2.2 %, −0.7 %).
- **F4:** The effect is mixed across coins and years, which is why a sample this size cannot show it clearly:
- **F5:** The size per case is small against the coin's swings and only modestly above cost. The unusual move is +0.49 % per 10-day case, which is 0.007 of a usual 14.09 % move (t 0.47). The normal drift adds +1.66 %, for a total of +2.15 %, which is 7.5 times the 0.29 % cost of a trade, while the unusual move alone is 1.7 times it. Separating the graded effect from noise therefore needs more cases.
- **F6:** More data is available than the test used. It ran on 12 coins, and the explore half holds only 5 of them with 97 cases. Rising calm days are only 13 % of coin-days. The data also holds LTC, ADA, LINK, UNI, AVAX, SOL, INJ, NEAR, SUI, TAO and ONDO on the same folds and daily bars.

## Ideas
- `063-01.d2.e1.e1.e2.e2.b1_raw-swing-rise-more-coins` (from F1, F4, F5, F6): In a rising, calm market, the larger a coin's one-day rise measured directly in units of its 30-day daily swing, the larger its rise over the next 10 days beyond the coin's normal drift, the move building only after the first few days.
- `063-01.d2.e1.e1.e2.e2.b2_swing-rise-continues-immediately` (from F1, F2, F3): In a rising, calm market, the larger a coin's one-day rise measured directly in units of its 30-day daily swing, the larger its rise over the next 10 days beyond the coin's normal drift, the move starting from the next day on rather than after a delay.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

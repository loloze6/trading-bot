---
line: 7.b inconclusive
backtest: 114-02.b1.b1.b1_month-end-volume-more-coins_1d
idea tested: 114-02.b1.b1.b1_month-end-volume-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4053 USD
---
## Findings
- **F1:** Step 5's result points the idea's way but is weak: the slope of 4-day excess return on the volume forecast is 0.00115 with t 1.08 over 693 cases on 93 month-end dates, and the unusual move per case is +0.32 % (t 0.30, 86 days). That is 0.033 of the coin's usual 4-day move (10.56 %) and 0.9 times the 0.34 % cost of a trade.
- **F2:** In the explore half, the volume grading the idea rests on is not there: the slope of 4-day excess return on the same-weekday volume ratio at month-end closes is 0.0021 (t 0.15, 136 cases). The heaviest quartile (mean ratio 1.82) returns -2.3 % excess, below the lightest quartile (ratio 0.29, -0.8 %).
- **F3:** The month's turn does not earn more than other days.
- **F4:** Volume around the month's turn is lighter than usual, not heavier, which goes against the brief's second prediction.
- **F5:** The month-end result is not stable across years or regimes.
- **F6:** The only clear grading at month-end closes is the coin's prior 5-day return, which looks like ordinary short-term momentum rather than anything to do with the month's turn.

## Ideas
- No ideas: The theme's effect is not in the data. Days around the month's turn earn no more than other days (F3) and trade on lighter volume, not heavier (F4). The idea's volume grading shows no slope (F2) in any year or regime (F5). The test already used every coin and fold available, so more data cannot sharpen it. The one clear grading at month end (F6) is a momentum effect off the theme, not shown to belong to the month's turn.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

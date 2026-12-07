---
line: 7.c no effect
backtest: 103-02.d1.b1_wide-day-uptrend-more-coins_1d
idea tested: 103-02.d1.b1_wide-day-uptrend-more-coins
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 3
cost: 0.6088 USD
---
## Findings
- **F1:** In rising agitated markets the day's width (range over the 20-day return standard deviation) does not predict the next 5 days. On the plan's grid the slope is -0.0108 (t -0.93 with the cases of one day together, 297 cases on 170 days). Across the five 5-day grid offsets its t runs from -1.30 to +1.17 with no stable sign. The 3-day and 10-day horizons do no better (t +0.72 and -0.09).
- **F2:** What the market did instead was lean the wrong way. Excess 5-day returns over the drift fall from +2.30 % and +2.37 % in the two narrowest width quintiles to -1.85 % in the widest (Spearman -0.11). The widest-minus-narrowest gap is negative on 5 of 6 coins (ATOM -0.4 %, BCH -9.3 %, BTC -2.4 %, ETH -2.9 %, ZEC -3.5 %; DOGE +2.7 % on 12 cases) and in 4 of 6 years.
- **F3:** The fade sits on up-closing days, which contradicts the brief's claim that direction does not matter. Among up-close days the width slope at 5 days has t -1.90 (133 cases, 91 days). Its t is negative or near zero on every grid offset (-1.90, -0.69, +0.20, +0.15, -1.49) and reaches -4.54 at 10 days on one offset. Excess return on up-close days is +3.58 % and +5.45 % in the two narrowest quintiles against -2.74 % in the widest (18 cases).
- **F4:** Wide down-close days carry neither the effect nor its opposite: the width slope has t +0.03 at 5 days (164 cases, mean excess -0.46 %). Across offsets the down-close t runs from -1.68 to +1.89.
- **F5:** The book's gain is the regime's drift, not width. The mean excess over the drift is only +0.57 % per 5-day case (t 0.80) and +1.39 % per 10-day case (t 1.01). The step-5 size is an unusual move of +0.09 % (t 0.11) inside a total move of +0.80 %. That total is 2.4 times the 0.33 % trade cost, while the unusual move is 0.3 times it.
- **F6:** The 20-day uptrend condition helps only through level, not grading. Cases with the close above its level 20 days earlier earn +1.03 % excess at 5 days (185 cases), against -0.19 % below it (112 cases). Even inside the uptrend the narrowest width quintile earns +3.37 % and the widest -1.57 % (29 and 44 cases).

## Ideas
- `103-02.d1.b1.c1_narrow-up-day-continues` (from F2, F3, F6): In a rising, agitated market, the narrower a day that closes up is in its high-to-low range against the standard deviation of the coin's daily returns over the past 20 days, the larger the coin's rise over the next 5 days.
- `103-02.d1.b1.c2_narrow-day-uptrend-rise` (from F1, F2, F5): In a rising, agitated market, the narrower a day's high-to-low range is against the standard deviation of the coin's daily returns over the past 20 days, the larger the coin's rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

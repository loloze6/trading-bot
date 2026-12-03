---
line: 7.g patterns
backtest: 077-02.g2_choppy-calm-swing-rise-carries_1d
idea tested: 077-02.g2_choppy-calm-swing-rise-carries
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3865 USD
---
## Findings
- **F1:** In choppy calm bars, the swing-scaled 14-day return carries no graded move. Over 7 days its quintiles show no order (mean unusual move by quintile, lowest to highest: -0.73 %, -5.00 %, +2.22 %, -4.11 %, -0.86 %), with a top-minus-bottom t of -0.03 and a Spearman of 0.014 on 77 non-overlapping cases. Over 1 day it is flat (Spearman -0.018, t 0.12, 443 cases). Over 3 days it is weak (Spearman 0.061, t 1.47, 146 cases). This agrees with step 5's verdict: +0.53 %, t 0.40, 182 cases.
- **F2:** On the 553 choppy calm coin-days of the explore half, the book shows no timing. The next-day return is +0.088 % when it holds a long position and +0.140 % when it is flat (Welch t -0.13). Among the days in a position, the share with a positive 14-day move is 230 of 249, so the position is almost always on a rise, yet it earns nothing more than the coin.
- **F3:** The book's gain on these days is concentrated and uneven.
- **F4:** No other angle stood out from chance once I count how many I tried. I looked at about 20 features over 3 horizons, plus groupings by weekday, coin, window and the trend before the chop. The strongest readings were:

## Ideas
- No ideas: In choppy calm long positions the swing-scaled move, the 30-day return, the range position, the day's shape, volume, the volatility change, the regime's age, the trend before the chop and the weekday showed no pattern with |t| ≥ 2 over about 20 angles. The book's profit rests on about ten coin-days, mostly one coin (XRP) and two windows (w13, w14), not on any effect.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.c no effect
backtest: 134-03_wide-swing-dip-carries-further_1d
idea tested: 134-03_wide-swing-dip-carries-further
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4564 USD
---
## Findings
- **F1:** In rising calm markets the swing level does not mark the falling coin, it marks the rising one: at 7 days the top third of the 20-day swing (standardised) rose +4.3 % (excess over the coin's drift +2.8 %, t 0.66, 34 cases on 25 days), against +1.0 % (excess -0.9 %, t -0.43) for the bottom third. Across all rising-calm grid bars the swing has no slope on the next 7-day excess (slope +0.004, t 0.33, 102 cases on 55 days), and none at 14 days (t -0.72, 45 cases).
- **F2:** The regime itself carried the coins up, which is what the short book fought: rising-calm 7-day grid bars gained +2.3 % (59 % rose, 150 cases on 84 days), against +1.8 % elsewhere. Rising-calm bars after a 3-day rise gained the most, +6.7 % over 7 days when the swing was in its top third (excess +5.1 %, t 0.89, 25 cases). The short book lost -16.75 bps a day in a position (Sharpe -1.19).
- **F3:** The fall continues only at the longer horizon. Rising-calm grid bars after a 3-day fall had a 14-day excess of -8.3 % (t -2.22, 21 cases on 14 days; raw -3.5 %, 43 % rose). At 7 days the same bars showed -0.6 % (t -0.27, 59 cases on 32 days), and at 3 days +0.3 % (t 0.39). The plan's 7-day horizon sits before the move.
- **F4:** The depth of the recent move grades the next move, and only inside rising calm. The 3-day return measured in units of the coin's 20-day usual daily move has a positive slope on the next excess: t 1.86 at 7 days (121 cases on 69 days) and t 1.89 at 14 days (50 cases on 30 days). The bottom third of the 3-day standardised return had a 14-day excess of -6.3 % (t -1.43, 17 cases), against +10.4 % for the top third. Outside rising calm the same slopes are flat (t 0.11 at 7 days, t 0.49 at 14 days, 679 and 316 cases).
- **F5:** The grading is fragile. Across coins, XRP carries it (5-day slope t 4.45, 13 cases), while BTC (t 1.30, 52 cases) and ZEC (t 0.47) are weak. Across years it reverses in 2021 (t -1.90, 28 cases), against 2020 (t 1.75, 46 cases).
- **F6:** Among the bars after a 3-day fall, a larger swing leans toward more falling, but faintly: slope on the excess -0.007 at 7 days (t -0.82, 36 cases) and -0.027 at 10 days (t -1.52, 33 cases on 22 days). The size check agrees: an unusual move of +0.29 % per case (strength 0.026) is about 1.0 times the 0.30 % cost of a trade, so no change of sizing or threshold rescues the 7-day version.

## Ideas
- `134-03.c1_scaled-dip-falls-over-two-weeks` (from F3, F4, F6): In a rising calm market, the more a coin has fallen over the past 3 days measured against its average absolute daily move over the past 20 days, the more its price keeps falling over the next 14 days.
- `134-03.c2_wide-swing-dip-two-weeks` (from F3, F6): In a rising calm market, when a coin has fallen over the past 3 days, the larger that fall and the larger its average absolute daily move over the past 20 days, the more its price keeps falling over the next 14 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

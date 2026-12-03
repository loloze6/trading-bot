---
line: 7.b inconclusive
backtest: 050-01.b1_calm-downtrend-fall-continuation-more-coins_1d
idea tested: 050-01.b1_calm-downtrend-fall-continuation-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3613 USD
---
## Findings
- **F1:** The tested effect sits only in the largest scaled falls. Among falling-calm grid bars on a 3-day grid, a 7-day fall below -1 of the scaled swing is followed by a flipped excess return of +2.8 % (z<-1.5, 23 cases, t 1.00) and +2.9 % (-1.5..-1, 16 cases, t 1.96). Falls between -1 and 0 give only +0.2 % (43 cases, t 0.16) and +0.3 % (69 cases, t 0.32), so the plan's average over all falls is diluted to the step-5 t of 1.14.
- **F2:** The same split holds within the strategy's own forecast. The largest |forecast| quartile earns +3.1 % excess over 3 days (41 cases, t 1.74, strength 0.35). The smallest quartile earns -1.2 % (41 cases, t -1.13). The middle two earn +0.4 % and +0.2 %.
- **F3:** Over 5 days the large-fall cases carry further than over 3. Bars with z<-1.5 give +4.7 % excess (16 cases, t 1.31) and bars at -1.5..-1 give +4.7 % (15 cases, t 2.41), with strength about 0.37. Falls between -0.5 and 0 give -0.6 % (39 cases, t -0.30).
- **F4:** The large-fall cases clear the cost of a trade. Their total move over 3 days is +1.9 % to +2.0 %, and over 5 days +3.2 % to +3.3 %, against 0.32 % per trade. All falls averaged give only +0.26 % (0.8 times the cost).
- **F5:** The effect is not spread evenly, so it may not hold out of sample. The z<-1 cases are concentrated in 2018 (29 of 39 cases, +3.7 %, t 1.73) and in BTC (+3.1 %, t 1.50) and LTC (+3.6 %, t 1.76). XMR is flat (-0.4 %, 5 cases). Among all forecast<0 cases, 2020 (-4.3 %, t -2.07) and window w13 (-7.7 %, t -2.24) went against the idea.
- **F6:** No more data is available. The test already used every coin and all four folds. Re-running the idea unchanged cannot sharpen its result; the clear answer is to narrow it to its strongest cases and its longer horizon.

## Ideas
- `050-01.b1.b1_large-calm-downtrend-falls-continue` (from F1, F2, F3, F4, F5): In a falling, calm market, a coin whose fall over the last 7 days is large against its 30-day daily-return swing keeps falling over the next 5 days. The further fall grows with how many units of its usual daily swing the 7-day fall spans, and it is concentrated in the falls of more than about one week's usual swing.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

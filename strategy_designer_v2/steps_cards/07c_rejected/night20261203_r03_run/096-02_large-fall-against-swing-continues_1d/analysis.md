---
line: 7.c no effect
backtest: 096-02_large-fall-against-swing-continues_1d
idea tested: 096-02_large-fall-against-swing-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6229 USD
---
## Findings
- **F1:** The tested situation did not decline: it rebounded. In rising calm markets, the down days of 2 or more 30-day standard deviations closing in their bottom quarter (11 cases, 9 days, by my recount on the explore windows) moved against the short by 1.11 % over 1 day (t -1.30), 2.45 % over 3 days (t -1.34) and 2.50 % over 5 days (t -1.34), with only 9 % to 27 % of them lower after 1 to 5 days; step 5's own measure agrees (54 cases, 43 days, -0.50 % over 5 days, t -0.42).
- **F2:** The grading runs the other way at short horizons: across those shock days, a deeper fall goes with a larger rebound. The correlation of the day's fall in standard deviations with the short-side unusual move is +0.345 at 1 day and +0.10 at 5 days, and the 4 days of 3 or more deviations rebounded 3.2 % in 1 day (t -3.95) and 5.3 % in 2 days (t -4.66).
- **F3:** Shorting an ordinary rising calm day also loses, because these coins keep climbing. Over all rising calm days the short-side unusual 5-day move is -1.32 % (195 cases, 119 days, t -1.37), and after a strong 5-day rise (5-day return 1.5 or more usual moves) it is -2.72 % at 5 days and -8.76 % at 15 days (t -2.69, 24 cases, 21 days).
- **F4:** The decline the theory expects shows later and only after a fall that lasts. In rising calm markets the shock days turn to a short-side gain of +3.53 % at 10 days (t 0.96, 10 cases), and days down 1.5 or more deviations gain +5.76 % at 20 days (t 1.49, 21 cases, 16 days). Days whose 10-day return is 1 or more usual 10-day moves down gain +14.1 % over 15 days (t 2.27, 13 cases, 12 days) and +14.8 % over 20 days (t 2.56, 15 cases, 13 days).
- **F5:** That later decline is graded and belongs to the calm regime. Among rising calm days with a negative 10-day return, a deeper 10-day fall goes with a larger 15-day decline (correlation of the 10-day fall with the short-side move -0.237 at 15 days, -0.231 at 20 days, against +0.065 at 1 day). The same 10-day falls in rising agitated markets give -3.54 % at 15 days (t -0.51, 16 cases), as the brief's own contrast requires.
- **F6:** The late decline is fragile. Its 15-day mean is carried by XMR (+45.3 %, 5 cases) and by 2020 (+45.6 %, 8 cases), with BTC +10.0 % (15 cases), ETH +5.2 % (16 cases) and ADA -9.7 % (4 cases). It rests on 13 to 15 non-overlapping cases. Its size is still far above the 0.30 % cost of a trade, where the tested 5-day idea's total move per case was -4.1 times that cost.

## Ideas
- `096-02.c1_shock-decline-over-weeks` (from F1, F4): In a rising, calm market, a day that closes near its low with a one-day fall that is large against the coin's usual daily move over the past 30 days is followed by a further fall over the next 20 days. The larger that fall against the usual move, the larger the decline that follows.
- `096-02.c2_calm-uptrend-ten-day-slide-continues` (from F4, F5, F6): In a rising, calm market, a coin whose 10-day return is a fall large against its usual 10-day move keeps falling over the next 15 days. The larger that 10-day fall against the usual move, the larger the decline that follows.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

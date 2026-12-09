---
line: 7.e profitable but not proven
backtest: 114-01.b1_smooth-rise-more-coins_1d
idea tested: 114-01.b1_smooth-rise-more-coins
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.6265 USD
---
## Findings
- **F1:** Most of what the book earns is the market's own rise, not timing. Of its 18.7 bps a day on the explore windows, 13.3 bps come from the position held times the coins' mean daily return, and only 5.5 bps are timing. The book's Sharpe of 1.42 barely beats holding's 1.39 over 2,174 days.
- **F2:** The gain sits in two coins and one year. LTC carries 30.5 % of it (against a 17.5 % share from drift) and BTC 24.9 %. 2017 alone gives 54 % of the gain, while 2018 takes back 17 %, and windows w7 to w9 are all negative (−4.1 %, −3.1 %, −9.6 %).
- **F3:** The tested forecast does predict, but at a shorter horizon than the plan's 14 days. On non-overlapping grids, the slope t of the excess return on the forecast is 2.33 at 5 days (2,427 cases), 1.68 at 7, 1.24 at 14 and 0.94 at 28. At 5 days, cases with a positive forecast beat flat ones by +0.73 % against −0.84 % (Welch t 2.22). At 7 days the gap is +1.33 % against −1.57 % (Welch t 2.63).
- **F4:** Smoothness adds nothing on the rising side. Among the 308 cases on the 14-day grid after a 28-day rise, the excess return regressed on both z(28-day return) and z(efficiency) gives t 0.28 for the size and −0.61 for the smoothness. The return-by-smoothness tercile table has no ordered pattern (the high-return row reads −6.40 % jumpy, +12.13 % mid, −1.95 % smooth).
- **F5:** On the falling side, smoothness orders the next 14 days the way the brief says. After a 28-day fall, the smoothest third of falls is followed by a mean excess return of −4.28 % (102 cases), the middle third by −2.38 % (101) and the jumpiest third by +0.53 % (101).
- **F6:** After a 28-day rise, the next 14 days split by agitation. The excess return is positive in every agitated regime: rising agitated +6.4 % (t 1.33, 75 cases), choppy agitated +10.0 % (t 1.03, 19) and falling agitated +5.3 % (t 1.04, 10). It is negative in every calm regime: rising calm −4.4 % (t −1.49, 42), choppy calm −6.5 % (t −1.61, 27) and falling calm −9.5 % (t −2.30, 34).
- **F7:** The book's own regime split agrees with F6.
- **F8:** The gain is not carried by a few trades. Over 1,416 trades, the top 10 make 22 % of the summed net trade return, the median trade is +2.24 % and 56.7 % of trades win.

## Ideas
- `114-01.b1.e1_smooth-rise-five-day-continuation` (from F3, F8): The more a coin has risen over the past 28 days and the more smoothly it rose (its net 28-day gain being a larger share of the sum of its daily moves), the more it keeps rising over the next 5 days.
- `114-01.b1.e2_agitated-smooth-rise-continues` (from F6, F7): In an agitated market, the more a coin has risen over the past 28 days and the more smoothly it rose, the more it keeps rising over the next 14 days.
- `114-01.b1.e3_smooth-decline-keeps-falling` (from F5): The more a coin has fallen over the past 28 days and the more smoothly it fell (its net 28-day loss being a larger share of the sum of its daily moves), the more it keeps falling over the next 14 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

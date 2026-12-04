---
line: 7.e profitable but not proven
backtest: 103-01.g2.d1.e1_calm-chop-widening-two-day-lift_1d
idea tested: 103-01.g2.d1.e1_calm-chop-widening-two-day-lift
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4341 USD
---
## Findings
- **F1:** On the explore half (w1 to w18), the book earns nothing on the days of its regime: its mean is −2.27 bps a day, with Sharpe −0.24 and t −0.23 over 332 days. Holding the same coins returned −17.7 bps a day, and the market's own rise accounts for +6.6 bps. So the step 6 Sharpe of 0.975 is carried by the check-half windows, not by anything visible here.
- **F2:** The trades are concentrated. Of 125 trades, net profits sum to −56.3 %, while the top 10 sum to +154.5 % and the top 5 to +100.6 %. ZEC is the only coin with a positive sum (+68.4 % over 26 trades). BTC (−25.6 %), LTC (−62.7 %) and ADA (−36.4 %) all lose.
- **F3:** By window, the gain sits in a few periods: w14 +11.3 % and w10 +5.7 %. w13 lost −14.3 % and w4 lost −8.0 %. By year, the book's mean ranges from −160 bps (2017, 5 coin-days) to +12.6 bps (2019).
- **F4:** The tested situation is not graded on the 2-day grid in the regime. The 3-day range widening's quintiles give excess returns of −1.24 %, −1.95 %, +0.98 %, −2.31 %, +1.43 % (36 cells each), with slope t 0.90. Cells with a positive forecast minus cells at zero is t 1.29 at 2 days, and about 0 at 1, 3, 5 and 10 days (−0.06, 0.18, −0.04, 0.02).
- **F5:** What does sort the 2-day move in the regime is the day's own direction and close location. The day's return scaled by the 20-day range has slope t −2.29 (180 cells, 137 days). Its lowest quintile is followed by +1.80 % excess and its highest by −1.40 %. Close location within the day's range has t −2.93: the quartile closing nearest the high gets −3.21 %, the second-lowest quartile +1.37 %.
- **F6:** The rebound after a down day needs width. Wide down days (3-day range above its 20-day average) are followed by +1.54 % excess over 2 days (34 cells), against +0.18 % for narrow down days (47). Wide up days get −1.96 % (47) and narrow up days −1.54 % (52).
- **F7:** The down-day rebound is fragile.

## Ideas
- `103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift` (from F5, F6, F4, F7): In a choppy, calm market, the wider a day's high-to-low range against the coin's average daily range of the past 20 days, and the nearer its close to the day's low, the larger the coin's rise over the next 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

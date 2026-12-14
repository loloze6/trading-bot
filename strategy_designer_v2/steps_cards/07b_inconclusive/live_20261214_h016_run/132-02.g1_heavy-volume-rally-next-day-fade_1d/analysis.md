---
line: 7.b inconclusive
backtest: 132-02.g1_heavy-volume-rally-next-day-fade_1d
idea tested: 132-02.g1_heavy-volume-rally-next-day-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3648 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but falls short of the bar. The mean excess next-day short return is +1.91 % with t 1.82 over 50 case days (56 cases), against a cost of 0.31 % per trade. On the explore half, the 21 cases with a spike of 2 or more in choppy agitated bars average +1.34 % (t 1.29, 20 days), and 62 % of them are positive.
- **F2:** The fade is carried by the heaviest-volume rallies and is near zero elsewhere.
- **F3:** The heavy-volume tilt holds on every coin that has cases. Among spikes of 1 or more, the heavy half's next-day short return is positive on all 5 coins: BTC +1.91 % (2), DOGE +1.27 % (2), ETH +1.71 % (6), LTC +1.13 % (13), ZEC +1.24 % (15).
- **F4:** The effect is a one-day effect, as the idea says. On the explore cases the excess short return is +1.34 % at 1 day (t 1.27), -0.18 % at 2 days (t -0.11) and -0.39 % at 3 days (t -0.18).
- **F5:** The unclear t comes from too few cases, not from a mixed sign.
- **F6:** More data is available than the test used. The record ran 7 of the brief's 12 coins (ALGO and DOGE in only 1 to 2 windows; GRT, CRV, AAVE, AVAX and INJ not at all). The data holds daily bars for 19 coins in folds A to D, including XMR, XRP, ADA, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO and ONDO, which this test never saw.

## Ideas
- `132-02.g1.b1_heavy-rally-fade-more-coins` (from F1, F2, F3, F5, F6): In a choppy, agitated market, after a day whose rise is large against the coin's usual daily swing over the past 20 days, the price falls over the next day, and the fall is larger the heavier that day's volume against its 20-day average volume.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

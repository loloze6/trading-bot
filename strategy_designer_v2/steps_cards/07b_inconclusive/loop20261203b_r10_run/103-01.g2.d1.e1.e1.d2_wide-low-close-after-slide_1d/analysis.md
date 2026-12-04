---
line: 7.b inconclusive
backtest: 103-01.g2.d1.e1.e1.d2_wide-low-close-after-slide_1d
idea tested: 103-01.g2.d1.e1.e1.d2_wide-low-close-after-slide
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3919 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but falls short of the bar. The day-clustered slope t of the 2-day excess return on the forecast is +1.50, over 501 cases on 330 days, against 2 needed to confirm. The forecast-weighted mean excess is +0.56 %, so the supporting check passes. The size is a +0.20 % unusual move per case (t 0.53, 321 days, strength 0.032).
- **F2:** The test ran on a thin slice of its own coin list. Of the 12 coins planned, only ADA, BTC, LTC and ZEC have records in the explore half (w1 to w18). The regime's days are 11 % of the coins' days. That leaves only 184 choppy-calm grid bars, and 81 of them after a 10-day fall. Most of the 19 coins with data (ETH, XMR, XRP, DOGE, TRX, LINK, AAVE, AVAX, SOL, INJ, NEAR and others) were never measured.
- **F3:** In the explore half, the idea's own quantity, (high − close) / 20-day mean range, read raw before the 60-day standardisation, shows clearly after a 10-day fall. Its clustered slope t on the 2-day excess return is +3.27 (81 cases, 64 days; weighted mean +1.31 %). Without the fall condition it is +2.72 (180 cases, 137 days), and after a 10-day rise only +1.35 (99 cases).
- **F4:** The graded effect points the same way on every coin, and the cases are spread thinly across coins and years. The per-coin slopes are all positive: ADA t 2.74 (11 cases), LTC 1.77 (82), BTC 1.33 (65), ZEC 1.23 (22). The years are positive from 2019 to 2021 (t 1.71, 1.85, 2.17) and negative in 2016 (t −0.86, 22 cases).
- **F5:** The rise grows with the signal in steps. Across the quartiles of the raw signal in choppy calm, the 2-day excess return climbs −2.71 %, −1.76 %, +0.49 %, +1.51 % (45 cases each). After a 10-day fall, the width quartiles give −3.88 %, −3.36 %, −1.13 %, +0.06 %. So the weak cases lose and only the strongest ones earn.
- **F6:** The book barely covers its costs. The total move per case is +0.38 %, 1.2 times the 0.32 % cost of a trade, and the unusual move is +0.20 %, 0.6 times that cost. The book's Sharpe is −0.05 and its Calmar −0.16. Paying needs the strongest cases (F5) as much as more data does.

## Ideas
- `103-01.g2.d1.e1.e1.d2.b1_wide-low-close-more-coins` (from F1, F2, F3, F4): In a choppy, calm market, after the coin has fallen over the past 10 days, the wider a day's high-to-low range against the coin's average daily range of the past 20 days, and the nearer its close to the day's low, the larger the coin's rise over the next 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

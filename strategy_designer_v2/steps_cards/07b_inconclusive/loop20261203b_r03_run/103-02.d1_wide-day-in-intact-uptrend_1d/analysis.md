---
line: 7.b inconclusive
backtest: 103-02.d1_wide-day-in-intact-uptrend_1d
idea tested: 103-02.d1_wide-day-in-intact-uptrend
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3576 USD
---
## Findings
- **F1:** Step 5's main measure lies on the side the idea predicts but short of the bar: the top-minus-bottom third of forecast gives +2.25 % excess over 5 days, Welch t 1.38, on 306 independent cases (102 per third), so it is neither confirmed (t of 2 needed) nor rejected (t of −2 needed).
- **F2:** The idea's size is not distinguishable from zero and is slightly negative. Per case the unusual 5-day move is −0.40 % (t −0.44 over 279 days, 374 cases, strength −0.024 of a usual 11.22 % move). The total move of +0.16 % is 0.5 times the 0.32 % cost of a trade. The book's profit (Sharpe 0.94) therefore rests on the coin's drift in the regime, not on the width.
- **F3:** The width gradient is not visible in the explore half. On the active cases (74), the top third has a mean excess 5-day return of −0.80 % against +0.18 % for the bottom third (Welch t −0.27). The sign of top minus bottom changes with the horizon: 1 day +1.44, 3 days −0.72, 10 days +0.31. On all rising-agitated grid cases (101), width against the 5-day return has Spearman 0.08 (p 0.41).
- **F4:** The split by the day's direction is noise, not a real effect. On the plan's grid, top-third down days give −6.3 % (t −1.70, 16 cases) and up days +8.9 % (t 2.28, 9 cases). Shifting the grid by one day reverses this: wide down days +6.8 % (t 1.18, 14 cases), wide up days −0.8 % (t −0.42, 20 cases). Step 5's failed supporting check (−2.2 % on 44 down-day cases) is equally fragile.
- **F5:** The test is short of cases where the regime lives. Only 4 of the 12 named coins ran in the explore half (ETH 36, XMR 24, XRP 14 active cases, ADA a single window). GRT, CRV, FIL and ATOM are not in the data, and rising agitated covers only 15 % of the coins' days. Many coins with data were never tried: BTC, LTC, ZEC, LINK, DOGE, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO.
- **F6:** Inside rising agitated, the 20-day-up condition separates the outcomes but not by width. With up20 > 0, all width thirds rise (+1.7 %, +5.5 %, +2.3 %; 16, 21 and 24 cases). With up20 ≤ 0 they fall (−0.2 %, −4.2 %, −1.1 %). The condition carries the drift; the width adds no graded effect.

## Ideas
- `103-02.d1.b1_wide-day-uptrend-more-coins` (from F1, F5, F2): In a rising, agitated market, while the coin's close stands above its close of 20 days earlier, the wider a day's high-to-low range is against the standard deviation of its daily returns over the past 20 days, the larger the coin's rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

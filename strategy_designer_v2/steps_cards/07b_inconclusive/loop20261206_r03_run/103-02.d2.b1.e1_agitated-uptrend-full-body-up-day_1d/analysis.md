---
line: 7.b inconclusive
backtest: 103-02.d2.b1.e1_agitated-uptrend-full-body-up-day_1d
idea tested: 103-02.d2.b1.e1_agitated-uptrend-full-body-up-day
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4055 USD
---
## Findings
- **F1:** The test's own result is on the predicted side but short of the bar: the slope of the 5-day unusual return on the forecast is +0.00106 with day-clustered t 1.05 (817 regime grid cases, 349 days). My own 5-day grid shows the same picture (slope +0.038, t 1.23, 358 cases, 204 days). Only 6 of the plan's 12 coins ran (BTC 146 grid cases, ETH 90, ATOM 44, ZEC 35, BCH 27, DOGE 16).
- **F2:** The effect is clearest over 2 days and fades by 5. On non-overlapping 2-day grids in rising agitated, the slope of the unusual return on the up-share is +0.037 with t 3.02 (906 cases, 515 days). It is +0.032 with t 1.79 over 3 days (603 cases) and t 1.23 over 5 days.
- **F3:** The 2-day slope holds in both halves of the explore data. In w1–w9 it is +0.035, t 2.35 (348 cases); in w10–w18 it is +0.037, t 2.05 (558 cases). It is not a single-period artefact.
- **F4:** Size: per case the move is about zero against a 0.33 % round trip. The bets' mean unusual 5-day move is −0.06 % (t −0.08, 789 cases), −0.002 of the coin's usual 11.90 % move. The total move is +0.62 %, 1.9 times the cost, so the book's gain is mostly the coin's drift.
- **F5:** The effect sits in up days against down days, not in the width of the day. Over 5 days up days average +1.18 % unusual (t 1.16, 170 cases) and down days −1.00 % (t −0.99, 188). The wider quartiles of range against the usual swing do worse: −0.31 % and −0.75 % against +0.89 % and +2.42 % for the narrower two. The up-share slope is t 3.43 at 2 days on the narrower half of days and t 0.82 on the wider half. This goes against the brief's claim that wider days carry the rise.

## Ideas
- `103-02.d2.b1.e1.b1_up-share-on-more-coins` (from F1, F4): In a rising, agitated market, the larger the share of a day's high-to-low range that its close stands above its open, the larger the coin's rise over the next 5 days.
- `103-02.d2.b1.e1.b2_up-share-two-day-continuation` (from F2, F3, F5): In a rising, agitated market, the larger the share of a day's high-to-low range that its close stands above its open, the larger the coin's rise over the next 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

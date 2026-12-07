---
line: 7.e profitable but not proven
backtest: 107-02.e2_recent-up-close-share-continuation_1d
idea tested: 107-02.e2_recent-up-close-share-continuation
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5982 USD
---
## Findings
- **F1:** On its 842 rising-calm days the book earns 48.4 bps a day, but 26.0 bps of that is the market's own rise and only 22.4 bps is timing (t 1.87). Holding the same coin-days earns more, 54.5 bps a day; the book's Sharpe of 2.65 beats holding's 2.19 only through lower variance, not a larger gain.
- **F2:** The book's edge over holding comes from its volatility sizing, not from the up-close share. The position correlates at -0.67 with the coin's 60-day swing and only at +0.50 with the forecast. A book sized by inverse volatility alone, on the same regime days, has a Sharpe of 3.21 against the actual book's 2.65.
- **F3:** The gain sits where the coin is calmest. The lowest third of 60-day swing carries 2.85 of the book's 3.63 summed gain, with a mean position of 1.28 against 0.45 in the highest third. On the 10-day grid, the lowest-swing third ends +9.2 % above holding and the highest -3.7 % (slope t -1.74, 74 cases). On the 20-day grid it is +21.8 % against -22.3 % (t -2.00, 36 cases).
- **F4:** The gain is concentrated in a few coins and days. BTC (+2.24) and ETH (+2.51) carry more than the whole book's summed gain, while LTC (-0.39), BCH (-0.19) and DOGE (-0.18) lose. The best 20 of 842 days hold 2.68 of the 4.08 total, and 2021 is negative (-0.19, timing -0.64).
- **F5:** The tested signal, the 10-day up-close share, is weak at the plan's horizon. On the 10-day grid its slope t is 1.78 (124 cases), and the slope stays positive with the past 10-day return controlled (0.20). At the 20-day horizon it is stronger: t 1.81 on 54 cases in round 1, and t 2.11 on 36 cases with the top third of share ending +13.5 % against +0.4 % for the bottom third.
- **F6:** Inside rising calm, the size of the past rise predicts better than its steadiness. The 20-day return gives a 10-day slope t of 2.79 (terciles -6.0 %, +2.3 %, +10.0 %); scaled by the coin's swing, its t is 3.34. This continuation is already held by the regime map (058-03 calm rise stretch, 063-01 calm swing scaled rise continues), so it is not a discovery.

## Ideas
- `107-02.e2.e1_steady-up-closes-twenty-days` (from F5, F1): In a rising, calm market, the larger the share of up closes over a coin's last 10 days, the more the coin rises over the next 20 days.
- `107-02.e2.e2_quietest-calm-uptrend-rises` (from F2, F3, F4): In a rising, calm market, the lower a coin's swing over its last 60 days, the more the coin rises over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

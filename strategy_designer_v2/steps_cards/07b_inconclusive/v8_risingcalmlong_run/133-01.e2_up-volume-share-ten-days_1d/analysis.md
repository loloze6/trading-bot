---
line: 7.b inconclusive
backtest: 133-01.e2_up-volume-share-ten-days_1d
idea tested: 133-01.e2_up-volume-share-ten-days
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.2311 USD
---
## Findings
- **F1:** The effect points the way the idea predicts but is too weak for this sample. Step 5's day-clustered slope t is 1.81 on 301 cases over 132 days, and its tercile check is positive (+5.2 %, Welch t 1.85). In the explore half, the forecast's slope on the 10-day excess return has t 1.93 on 121 cases, and the raw up-volume share's slope has t 1.76 on 98 cases.
- **F2:** The effect is graded and in the right order. On the explore half's 10-day grid, the mean excess return rises across the forecast quintiles: −1.6 %, −1.3 %, +1.7 %, +5.2 %, +9.0 % (about 20 cases each). It does not sit in one tail.
- **F3:** The test did not measure the idea at the wrong horizon. The same slope is positive at 5 days (t 1.47, 246 cases) and 20 days (t 0.96 for the forecast, 1.53 for the raw share), and 10 days gives the strongest reading (t 1.93). Changing the horizon would not clear the bar.
- **F4:** The lean is not just the coin's own recent path. With the share stripped of its link to the 20-day return, the slope stays positive: t 1.49 at 10 days and t 2.11 at 20 days. The 20-day return alone has t 1.30 at 10 days.
- **F5:** The cases are too few and spread too thin to localise the effect. Over 10 days there are only 98 raw-share cases in the explore half, from BTC (37), ETH (35), ZEC (10), XRP (9), BCH (6) and DOGE (1). The per-coin slopes are positive but each has t ≤ 1.13 (BTC 1.03, ETH 1.13, ZEC 0.22). By year the slopes are mixed: 2019 is −0.35 (t −1.04) and 2016 and 2020 are positive. No coin, year or regime part carries the effect clearly, so narrowing would only leave fewer cases.
- **F6:** The move is large against the cost of a trade, so more data is what is missing, not a bigger move. Per case the unusual move is +3.57 % (t 2.10 over 172 days, strength 0.205) and the total move is +5.33 %, against a cost of 0.32 % per trade. Only 12 % of the coins' days are rising calm, and the plan's 12 coins ran on 7 symbols only, so the test is short of cases. The data offers more coins on the same folds: LTC, XMR, ADA, LINK, TRX, UNI, AAVE, SOL, NEAR, SUI, TAO and ONDO.

## Ideas
- `133-01.e2.b1_up-volume-share-more-coins` (from F1, F2, F5, F6): In a rising calm market, the larger the share of a coin's last 20 days of volume that traded on its up days, the more its price rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

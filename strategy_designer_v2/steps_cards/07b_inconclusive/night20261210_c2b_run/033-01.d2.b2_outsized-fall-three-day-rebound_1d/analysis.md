---
line: 7.b inconclusive
backtest: 033-01.d2.b2_outsized-fall-three-day-rebound_1d
idea tested: 033-01.d2.b2_outsized-fall-three-day-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5257 USD
---
## Findings
- **F1:** The test's main measure points the way the idea predicts but falls short of the bar. The slope t is +1.11 on 410 grid cases over 196 days, and the mean 3-day excess return is +0.75 %. The idea's size is +0.33 % unusual move per case (t 0.66, 375 days), a strength of 0.038.
- **F2:** The effect is clearest over the next day rather than over three days. On falling-agitated down days on the explore half, the 1-day slope of excess return on the scaled fall has t 2.09 (1.73 with cases of one day together, 154 cases, 102 days), with a mean excess of +0.60 % and a strength of 0.106. At 3 days the clustered slope t drops to 1.10 (47 cases, 32 days).
- **F3:** At 1 day the rebound grows steadily with the fall. Across quartiles of the scaled fall, with means of 0.08, 0.25, 0.52 and 1.08 usual daily moves, the next-day excess is -0.05 %, +0.15 %, +0.84 % and +1.45 %, and the share of rises is 46 %, 47 %, 53 % and 64 %. At 3 days the quartiles are not ordered: +0.99 %, -1.52 %, -0.30 %, +4.56 %.
- **F4:** Over three days the regime's own move drowns the fall's signal. Falling-agitated up and flat days earn +1.57 % excess over 3 days (64 cases), more than down days' +0.96 % (47 cases). At 1 day, up days earn +0.42 % against +0.60 % for all down days and +1.15 % for the upper half of falls.
- **F5:** The 1-day graded rebound is the same effect seen across the whole data, so it is not peculiar to a few cases. In all regimes the 1-day slope t is 4.83 on 2,565 down-day cases, and the next-day excess rises from -0.18 % to +2.58 % as the scaled fall goes from under 0.5 to over 3 usual moves.
- **F6:** On cost, the larger falls carry the biggest moves. Over one day, the upper half of falling-agitated falls has a total move of +1.51 % per case against the lower half's +0.42 %. Both sit against a trade cost of 0.34 %, and the tested 3-day total move is only 1.7 times that cost.
- **F7:** The cases are few because the regime is rare. It covers 11 % of the coins' days, and the explore half held only 4 coins with falling-agitated down days: LTC 62, ETH 39, XMR 30 and ATOM 23 one-day cases. The plan's other coins, and the 19 coins available, were barely used.

## Ideas
- `033-01.d2.b2.b1_outsized-fall-rebound-more-coins` (from F1, F7): In a falling, agitated market, the larger a coin's one-day fall measured against the standard deviation of its daily returns over the past 30 days, the larger its rise over the next three days.
- `033-01.d2.b2.b2_outsized-fall-next-day-rebound` (from F2, F3, F4, F5, F6): In a falling, agitated market, the larger a coin's one-day fall measured against the standard deviation of its daily returns over the past 30 days, the larger its rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

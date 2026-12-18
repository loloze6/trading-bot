---
line: 7.b inconclusive
backtest: 133-06.b2_underrun-bounce-on-market-falls_1d
idea tested: 133-06.b2_underrun-bounce-on-market-falls
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4387 USD
---
## Findings
- **F1:** The tested situation's rebound lives at the next day and is gone by day 3: on each horizon's own grid, the mean excess return over holding the coin is +0.73 % at 1 day (t 2.04, 1884 cases over 732 days, 52.8 % above 0), +1.24 % at 2 days (t 1.48, 914 cases), +0.53 % at 3 days (t 0.55), -0.78 % at 5 days (t -0.61) and +0.17 % at 10 days (t 0.09). The plan's 2-day horizon therefore measured the effect after it had started to fade.
- **F2:** The rebound is graded by the depth of the other coins' fall, more than by the coin's gap. By quintile of the others' fall (in the coin's usual 1-day moves), the next-day excess is +1.77 % (t 2.50) for the deepest, then +1.51 % (t 2.49), +1.09 % (t 0.97), -0.33 % (t -0.82), and -0.42 % (t -0.88) for the smallest. The Spearman correlation with the next-day excess is 0.146 for the fall and 0.096 for the gap (0.155 for their sum, n 1884).
- **F3:** The two strengths together make the clearest cases. The deepest gap quintile on the two deepest-fall quintiles gives +3.27 % next day (t 3.33, 209 cases, 66.5 % above 0). The same deepest gap on milder falls gives -0.48 % (t -0.75, 170 cases).
- **F4:** The effect shows in agitated markets and not in calm ones: next-day excess +1.06 % (t 2.58, 519 cases over 309 days) when agitated, -0.03 % (t -0.09, 456 cases) when calm, and +0.91 % (t 1.62) when the agitation is unknown. Across trends it is similar: choppy +0.72 %, falling +0.49 %, rising +0.95 %, all with t between 1.4 and 1.7.
- **F5:** The falling-day condition matters. An underrun on a day the others rose is followed by a next-day excess of -0.32 % (t -1.70, 2999 cases), against +0.73 % on falling days. The deepest underrun quintile over all days gives only +0.80 % (t 2.29), while the shallowest gives -0.49 % (t -2.30).
- **F6:** The effect is uneven across coins and years, which adds noise at the plan's horizon. XMR carries it at t 3.89 (+1.22 %, 326 cases); LTC is flat (-0.03 %, t -0.09, 381 cases); DOGE's +3.28 % mean comes with a negative median. 2019 is flat (-0.02 %, t -0.04), while 2020 (+0.84 %, t 1.69) and 2021 (+1.22 %, t 1.44) are positive.
- **F7:** Against the cost, the next-day move is large enough. The 1-day total move is +1.13 % (t 3.17) and the excess +0.73 %, against 0.34 % for one trade, whereas the plan's 2-day unusual move was +0.20 %, 0.6 times the cost. The test already used every coin and fold the data holds for this list, so more data is not the lever; the horizon and the depth of the market's fall are.

## Ideas
- `133-06.b2.b1_next-day-underrun-bounce-falling-market` (from F1, F2, F3, F5, F7): A coin whose one-day return drops further below the average one-day return of the other coins in its market, on a day when those other coins themselves fell, rises over the next day. The larger the other coins' own one-day fall and the larger that drop under the group, the larger the rise.
- `133-06.b2.b2_agitated-underrun-next-day-bounce` (from F1, F2, F4): In an agitated market, a coin whose one-day return drops further below the average one-day return of the other coins in its market, on a day when those other coins themselves fell, rises over the next day. The larger the other coins' own one-day fall and the larger that drop under the group, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

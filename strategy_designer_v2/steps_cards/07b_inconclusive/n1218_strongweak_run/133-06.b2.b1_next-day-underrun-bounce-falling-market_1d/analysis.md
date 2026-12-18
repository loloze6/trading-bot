---
line: 7.b inconclusive
backtest: 133-06.b2.b1_next-day-underrun-bounce-falling-market_1d
idea tested: 133-06.b2.b1_next-day-underrun-bounce-falling-market
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5984 USD
---
## Findings
- **F1:** The idea's next-day bounce sits almost entirely in the largest market falls. Among situation cases split into quintiles of the other coins' one-day move, the largest-fall quintile (others' mean −9.4 %) has a next-day unusual move of +3.12 % per case (t 2.27, 152 days). Quintiles 2 to 4 (others −2.4 % to −0.4 %) have +0.17 %, −0.19 % and −0.32 % (t 0.36, −0.43, −0.67). By decile, the largest fall (others −12.1 %) gives +3.61 % (t 3.08, 80 days, 67 % of cases up), and the smallest falls give −1.01 % (t −1.61).
- **F2:** The gradient holds as a straight line across the whole situation. The next-day unusual move regressed on the others' one-day move has slope −0.42 (t −6.4), and on the coin's gap under the group slope −0.37 (t −3.0). Both point the idea's way: a larger fall and a larger shortfall give a larger rise.
- **F3:** The result is unclear because the many small-fall days, which carry no effect, dilute the few large-fall days. Over all 1,884 situation cases the unweighted next-day move is +0.73 % (t 2.04, 732 days). Outside the strong corner (both the market-fall and gap quintiles 0–1) it is +0.17 % (t 0.68, 659 days); inside that corner it is +3.13 % (t 2.30, 213 days).
- **F4:** The test measured the right horizon, but the effect lives in agitated markets. By horizon the move is t 2.04 at 1 day, 1.58 at 2 days, 1.34 at 3 days and 0.16 at 5 days. By agitation it is +1.06 % in agitated markets (t 2.58, 309 days) against −0.03 % in calm ones (t −0.09, 290 days). Within the largest-fall quintile it is +2.95 % agitated (t 2.41) against +0.36 % calm (t 0.52).
- **F5:** The large-fall bounce is broad, not carried by one coin or a few days.
- **F6:** The tested book's size barely pays for itself, while the large-fall cases would. Its total move per case is +0.38 % against a cost of 0.34 % per trade (1.1×), and its unusual move is +0.26 % (t 1.61). The largest-fall cases move about +3 % per case, roughly 9 times the cost.
- **F7:** The step-5 result points the idea's way but falls short of the bar (t 1.78 over 1,702 days, supporting check +0.66 %). More coins are available than the run used: BTC, ETH, ZEC, LINK, UNI, AAVE, AVAX, SOL and NEAR are not among the tested 12.

## Ideas
- `133-06.b2.b1.b1_underrun-bounce-more-coins` (from F2, F5, F7): A coin whose one-day return drops further below the average one-day return of the other coins in its market, on a day when those other coins themselves fell, rises over the next day. The larger the other coins' own one-day fall and the larger that drop under the group, the larger the rise.
- `133-06.b2.b1.b2_agitated-underrun-next-day-bounce` (from F4, F1, F2): In an agitated market, a coin whose one-day return drops further below the average one-day return of the other coins in its market, on a day when those other coins themselves fell, rises over the next day. The larger the other coins' own one-day fall and the larger that drop under the group, the larger the rise.
- `133-06.b2.b1.b3_crash-day-laggard-next-day-bounce` (from F1, F3, F5, F6): A coin whose one-day return drops further below the average one-day return of the other coins in its market, on a day when those other coins themselves fell sharply, rises over the next day. The rise grows steeply with the size of the other coins' fall, so most of it follows their deepest one-day falls.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

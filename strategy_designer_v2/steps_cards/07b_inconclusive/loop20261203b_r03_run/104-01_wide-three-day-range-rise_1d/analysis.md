---
line: 7.b inconclusive
backtest: 104-01_wide-three-day-range-rise_1d
idea tested: 104-01_wide-three-day-range-rise
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3590 USD
---
## Findings
- **F1:** Step 5's main measure is on the side the idea predicts but short of the bar: the upper-half minus lower-half excess 5-day return is +1.24 % (Welch t 1.23, 279 against 280 grid cases), yet only about 15 % of the coins' days are rising agitated, and in the explore half the regime holds just 101 grid cases on 3 coins (ETH 44, XMR 34, XRP 23).
- **F2:** The effect is not graded across the range: by quintile of the 3-day range ratio, the excess 5-day return is +0.7 %, +1.7 %, +0.0 %, -2.0 % and then +6.3 % in the widest fifth (ratio about 3.2, 20 cases); the excess 10-day return is +12.4 % there. The forecast split's gain comes from the widest stretches only.
- **F3:** At longer horizons the split points the same way and reads stronger: the upper-minus-lower excess return is +0.02 % over 1 day (t 0.02), +0.85 % over 5 days (t 0.29) and +6.2 % over 10 days (t 1.33). The rank correlation between the ratio and the excess return is -0.06 at 1 day, 0.16 at 5 days and 0.17 at 10 days.
- **F4:** The 3-day stretch adds something beyond the latest single day's range: in a regression of the excess 5-day return on both, the 3-day ratio has slope 0.055 (t 2.09) while the single-day ratio has slope -0.061 (t -1.43), over 101 cases.
- **F5:** The effect is mixed across subsets, which is what holds the t down. By coin, ETH is +0.8 % (t 0.27), XMR +2.5 % (t 0.69) and XRP -2.0 % (t -0.21). By window, w15 is +4.2 % and w16 -3.3 %. After a 3-day rise, a wide stretch gives +4.6 % excess over 5 days (31 cases); after a 3-day fall it gives -2.9 % (19 cases).
- **F6:** Across all cases the idea's size is nil: the unusual move is -0.11 % per case (t -0.12, 293 days, strength -0.001). The total move of +0.44 % is mostly the coins' drift and is only 1.4 times the 0.32 % cost of a trade.
- **F7:** More data is available than the test used. GRT, CRV, FIL and ATOM have no data in the workflow. BTC, LTC, ZEC (all folds), LINK and UNI (folds A and D, part of B and C) and AVAX, SOL, NEAR, SUI, TAO and ONDO (folds A and/or D) were not tested and would add rising agitated cases.

## Ideas
- `104-01.b1_wide-three-day-range-more-coins` (from F1, F4, F5, F7): In a rising, agitated market, the wider a coin's high-to-low range over the last 3 days, measured against its average daily range over the past 20 days, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

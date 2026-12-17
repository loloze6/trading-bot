---
line: 7.b inconclusive
backtest: 134-01.g1.b1.g1.d1.d2.b2.b1_sharper-unbounced-fall-more-coins_1d
idea tested: 134-01.g1.b1.g1.d1.d2.b2.b1_sharper-unbounced-fall-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4016 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but stops just short of the bar: the mean excess short return over 20 days is +4.64 % per case (t 2.03, 122 cases on 68 days), and the slope of the return on the fall's depth has the predicted sign (deeper fall, lower return) with t 1.88, under the 2 needed. That is 0.183 of a usual 20-day move, and 15.0 times the 0.31 % cost of a trade.
- **F2:** The record ran on the brief's 12 coins, not on the idea's 19. In the explore half only 7 coins appear (ADA, ALGO, DOGE, LTC, TRX, XMR, XRP), and LTC and XMR give 20 of the 25 grid cases (10 each). BTC, ETH, ZEC, LINK, UNI, AAVE, SOL, INJ, SUI, TAO and ONDO, which the idea names and the data holds, were never tested.
- **F3:** On the explore half the short gain grows with the horizon, with one grid per window and the cases of a day summed: +5.0 % over 5 days (t 1.87, 28 cases, 20 days), +8.0 % over 10 days (t 2.67, 27 cases, 19 days) and +15.2 % over 20 days (t 3.25, 25 cases, 17 days). The slope on the fall's depth has the predicted sign at every horizon, with t −3.05, −3.89 and −4.06.
- **F4:** The grading rests on very few cases. Taking the first day of each event (27 events on 19 days), the deepest fifth of falls (−4.65 usual moves) is followed by a +36.3 % excess short over 20 days. The other four fifths give between +4.9 % and +12.5 %, with no order among them. Without the deepest fifth the slope is +0.008 with t 0.08 (21 events), so the slope's t depends on about 6 cases.
- **F5:** The effect is not confined to one trend or one period. The 20-day excess short is positive when the coin is falling (+18.1 %, 16 events), rising (+16.2 %, 6) and choppy (+6.6 %, 5), and in every year with cases (2016 +5.3 %, 2018 +20.1 %, 2019 +16.4 %, 2020 +40.5 %, 2021 +6.5 %). The test is therefore short of cases rather than measuring the idea in the wrong place.
- **F6:** How far the close slid below the fall day's close does not grade the later fall: the slope of the 20-day excess short on the slide's depth has t 0.51. The idea is right to grade on the fall's sharpness, not on the slide.

## Ideas
- `134-01.g1.b1.g1.d1.d2.b2.b1.b1_unbounced-sharp-fall-all-coins` (from F1, F2, F4, F5): In a calm market, after a one-day fall that is sharp against the coin's usual daily move and a close two days later below that fall day's close, the sharper that one-day fall was (in usual daily moves), the larger the coin's fall over the next twenty days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

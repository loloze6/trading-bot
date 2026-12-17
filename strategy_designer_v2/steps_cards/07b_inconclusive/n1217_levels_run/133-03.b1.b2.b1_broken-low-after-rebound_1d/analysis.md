---
line: 7.b inconclusive
backtest: 133-03.b1.b2.b1_broken-low-after-rebound_1d
idea tested: 133-03.b1.b2.b1_broken-low-after-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6700 USD
---
## Findings
- **F1:** Step 5's main measure is on the side the idea predicts but short of the bar: the mean excess short return over 10 days is +2.20 % with t 1.79 on 167 independent days, and the unusual move alone has t 2.19 (511 days, strength 0.098); in the explore half the 72 cases on 58 days give +3.24 % with t 1.30, so the effect is positive but too thinly sampled.
- **F2:** The cases are few and fall on few coins: in the explore half only 8 coins produced any case, mostly LTC (24), XRP (17) and XMR (12), with 1 each on ALGO and FIL; many coins available in the data (BTC, ZEC, ADA, LINK, TRX, UNI, AAVE, SOL, INJ, NEAR, SUI, TAO, ONDO) were never tested.
- **F3:** The market's own drift hides the effect: the excess short return is +3.24 % per case over 10 days, but the total short return is -1.21 %; over 20 days it is +4.84 % excess against -5.35 % total, so the coins' normal rise takes most of what the short catches.
- **F4:** The grading is weak, which is why the supporting check failed: the rank correlation between |forecast| and the excess return is 0.08 and between raw height and the excess return 0.10; by quartile of |forecast|, the means are +4.32 %, -0.65 %, +2.51 % and +6.80 % (top quartile t 2.66 on 18 days), so the gain is not monotonic.
- **F5:** The effect is stronger on a shorter horizon and in calm markets but stays sparse: over 5 days all cases give +2.77 % with t 2.52 (107 days); over 10 days calm cases give +5.84 % with t 1.92 (37 days) against -1.64 % with t -0.42 (23 days) elsewhere; by year, 2020 is the one negative year (-7.46 %, 11 days).

## Ideas
- `133-03.b1.b2.b1.b1_broken-low-more-coins` (from F1, F2): When a coin closes below a low it had bounced from several times over the past 90 days, it keeps falling over the next 10 days, and the higher its close still sits above its lowest low of the past 20 days, the larger the further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

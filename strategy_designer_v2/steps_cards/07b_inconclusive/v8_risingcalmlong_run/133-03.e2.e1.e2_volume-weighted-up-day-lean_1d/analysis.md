---
line: 7.b inconclusive
backtest: 133-03.e2.e1.e2_volume-weighted-up-day-lean_1d
idea tested: 133-03.e2.e1.e2_volume-weighted-up-day-lean
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.3871 USD
---
## Findings
- **F1:** The test's result is on the side the idea predicts but short of the bar: the slope is +0.00317 with a t of 1.62 on 301 regime grid cases (149 with a forecast above 0, 132 days). The idea's size is clear: an unusual move of +3.78 % per case over 10 days (t 2.53, 184 days), or 0.228 of the coin's usual move, which is 11.9 times the 0.32 % cost of a trade.
- **F2:** In the explore half (121 rising-calm grid cases), the next 10 days ran +5.7 % above holding after a positive forecast (60 cases) against −1.2 % after a zero forecast (61 cases). The effect sits mostly in the strongest leans: the top lean quintile gave +12.5 %, the two lowest −3.6 % and −3.0 %, and the middle quintiles were mixed (+5.6 %, −1.1 %).
- **F3:** The effect grows with the horizon.
- **F4:** The cases are thin and spread unevenly.
- **F5:** The lean is not the price's own path.
- **F6:** The test is short of cases rather than short of effect.

## Ideas
- `133-03.e2.e1.e2.b1_volume-weighted-up-day-lean-more-coins` (from F1, F5, F6): In a rising calm market, the more a coin's heaviest-volume days of the last 10 days are its up days (its 10-day volume-weighted mean daily return above its plain mean daily return), the more its price rises over the next 10 days.
- `133-03.e2.e1.e2.b2_up-day-volume-lean-20-days` (from F2, F3, F5): In a rising calm market, the more a coin's heaviest-volume days of the last 10 days are its up days (its 10-day volume-weighted mean daily return above its plain mean daily return), the more its price rises over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

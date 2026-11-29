---
line: 7.b inconclusive
backtest: 092-03_light-volume-range-low-fall_1d
idea tested: 092-03_light-volume-range-low-fall
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3832 USD
---
## Findings
- **F1:** The test's result is on the side the idea predicts but well short of the bar: a +0.75 % unusual 5-day fall per case with t 1.18 over 426 cases on 300 days. In the explore half the 62 cases average +0.94 % (median +3.7 %, 65 % positive) with t 0.61, and 0.52 with the cases of one day taken together. Winsorised at 5 % the mean is still only +1.09 % (t 0.78), so a few large rebounds drown a mostly positive effect.
- **F2:** The idea's situation does show a fall. On the 21 non-overlapping grid bars where the close is within 2 % of its 30-day low after a 30-day return within ±10 %, the unusual move in the short direction is +7.7 % over 5 days (t 4.45) and +4.4 % over 3 days (t 3.43).
- **F3:** Light volume is not what carries that fall in the explore half. The heaviest-volume third of situation bars falls 11.3 % (8 bars, t 3.38) against 5.7 % for the lightest third (6 bars, t 1.60). The Spearman between the volume ratio and the 5-day fall is +0.21. Situation bars outside a bet fall 10.2 % (t 3.24) against 5.3 % inside one (t 3.46).
- **F4:** The cases' result is mixed across forecast strength, periods and coins:
- **F5:** Over 10 days the same cases fall more, +6.0 % (56 cases, t 2.74, on cases taken once per 5-day cell). The plan's 5-day horizon catches only +0.94 % of it.
- **F6:** A trade cannot pay at this size:
- **F7:** The test had few cases per coin. CRV, FIL, GRT and AAVE ran 2 windows each and ALGO and TRX ran 4. Thirteen other coins in the available data (BTC, ETH, LTC, XMR, XRP, LINK, UNI, AVAX, SOL, NEAR, SUI, TAO, ONDO) were not used.

## Ideas
- `092-03.b1_light-volume-range-low-more-coins` (from F1, F2, F4, F7): When a coin closes near its lowest close of the past 30 days after a flat 30 days, the lighter that day's volume compared with its average volume over the past 30 days, the larger its fall over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

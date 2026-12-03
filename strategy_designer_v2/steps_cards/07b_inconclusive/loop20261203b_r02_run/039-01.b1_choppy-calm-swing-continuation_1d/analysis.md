---
line: 7.b inconclusive
backtest: 039-01.b1_choppy-calm-swing-continuation_1d
idea tested: 039-01.b1_choppy-calm-swing-continuation
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2484 USD
---
## Findings
- **F1:** Step 5's main measure points the way the idea predicts but falls short of the bar. The slope of the 5-day excess return on the forecast is +0.000614 with a day-clustered t of 1.33, on 537 independent cases over 257 days. The supporting check passed: the large-|forecast| half beat the small half by 2.02 points.
- **F2:** The test used little of the data the idea names. The record ran on 12 coins, only 6 of which (ETH, XRP, XMR, ZEC, DOGE, INJ) are among the brief's 19. The explore half holds just 5 coins and 108 five-day choppy-calm cases. Thirteen of the idea's coins were never run (BTC, LTC, ADA, LINK, TRX, UNI, AAVE, AVAX, SOL, NEAR, SUI, TAO, ONDO), so more data is available.
- **F3:** In the explore half the effect is weak but not reversed over short horizons. The slope on the forecast is positive at 1, 3, 5 and 10 days: 0.98, 2.55, 4.22 and 11.1 bp per forecast unit, with t 0.60, 0.45, 0.54 and 0.76 on 553, 183, 108 and 55 cases. It turns negative only at 20 days, with t -1.54 on 28 cases.
- **F4:** The effect is mixed rather than confined to one part of the data, so no condition isolates it:
- **F5:** On the long side the continuation is not graded, and it is far too small for this sample:

## Ideas
- `039-01.b1.b1_swing-continuation-full-coins` (from F1, F2, F3): In a choppy, calm market, the more of its own 20-day daily swings a coin's 20-day rise spans, the more it rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

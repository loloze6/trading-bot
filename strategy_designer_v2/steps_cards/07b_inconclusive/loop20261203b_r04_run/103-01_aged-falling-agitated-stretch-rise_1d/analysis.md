---
line: 7.b inconclusive
backtest: 103-01_aged-falling-agitated-stretch-rise_1d
idea tested: 103-01_aged-falling-agitated-stretch-rise
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3674 USD
---
## Findings
- **F1:** Step 5's main measure points the way the idea predicts but falls short of the bar: the slope of the 5-day excess return on the stretch-age forecast is positive with a day-clustered t of 1.32, on 276 grid cases over 161 distinct days, against the t ≥ 2 needed to confirm.
- **F2:** The effect's size per case is zero. The unusual move is -0.01 % per 5-day case (t -0.01, 66 days), a strength of -0.001 of the coin's usual 10.06 % move. The whole total move of +0.36 % is the coin's normal drift of +0.38 %. So the age grading, not the level of the rebound, is the only thing the test can find.
- **F3:** The test ran on thin data. Of the 12 coins named, only LTC appears in the explore half (9 windows, w10 to w18), and there it gives just 33 non-overlapping 5-day cases in the regime with a non-zero forecast. Several named coins (ALGO, GRT, BCH, DOT) are not among the coins with data. Coins that do have data (BTC, ETH, LINK, UNI, AAVE, AVAX, SOL, NEAR, SUI, TAO, ONDO) were left out.
- **F4:** On LTC the age grading is positive but weak, and it is not monotonic. The day-clustered t of the excess return on the stretch's age is 0.44 at 5 days and 0.76 at 10 days. By age quintile at 5 days, the excess returns run:
- **F5:** Depth does not explain the grading in its place, though it is tied to age (correlation 0.78 at 5 days). The deepest third of cases (mean 57 % below their 60-day high) earns -0.5 % over holding, against +4.8 % and +5.8 % for the shallower thirds. The age correlation within LTC's windows is positive in all four windows with cases (0.15 to 0.55), but near zero in 2020 taken as a year (-0.03).

## Ideas
- `103-01.b1_stretch-age-on-more-coins` (from F1, F3, F4): In a falling, agitated market, the more days a coin has spent in its current falling, agitated stretch, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.e profitable but not proven
backtest: 103-03.b1_aged-agitation-more-coins_1d
idea tested: 103-03.b1_aged-agitation-more-coins
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3674 USD
---
## Findings
- **F1:** The book's gain came from late in falling stretches, not early ones: on the 406 regime coin-days it earned 0.2 bps a day in the youngest third of the falling run (1 to 15 days, the coin's own mean -14.7 bps), 27.4 bps in the middle third (15 to 30 days, coin +39.8 bps) and 72.2 bps in the oldest third (30 to 61 days, coin +141.8 bps); the oldest third gave 0.98 of the 1.36 total.
- **F2:** The age of the falling trend grades the 5-day excess return better than the agitation age the plan tested: slope t 2.67 (Spearman 0.27) on the falling-trend run length and 2.62 on the run length in the falling agitated regime, against 1.38 on the agitation run length, over 79 non-overlapping cases. Without runs that start at a window's edge (53 cases) the falling-run slope t is 2.17.
- **F3:** By thirds of the falling-run age, the 5-day return rises from +0.27 % (hit rate 46 %) to +3.02 % (54 %) to +6.64 % (67 %), 26 to 27 cases each; at 10 days the falling-run Spearman is 0.45 (slope t 2.45, 39 cases).
- **F4:** Depth does not explain it away, but the variables cannot be separated here: 60-day depth alone has a slope t of 1.88, and in a joint regression with the falling-run age and the agitation age no variable reaches t 1 (falling run 0.92, depth 0.31, agitation 0.41).
- **F5:** Most of the gain is timing, not the market's rise: 33.4 bps a day in total, of which 9.5 bps comes from the coins' own drift and 23.8 bps from timing.
- **F6:** The gain is concentrated in one window and a few days: w17 (2021) gives 0.93 of the 1.36 total on 184 of the 406 coin-days, spread over all four coins (BTC 0.25, LTC 0.32, XRP 0.14, ZEC 0.21). The top 10 coin-days give 0.73.
- **F7:** Outside w17 the falling-run slope weakens to t 1.45 over 42 cases, but its oldest third still leads at +6.40 % over 5 days, against +2.76 % for the youngest and +2.34 % for the middle. The plan's own age column was not recorded in the regime (0 non-null values), so the step 5 verdict did not read the agitation age where the book earns.

## Ideas
- `103-03.b1.e1_aged-downtrend-agitated-rebound` (from F1, F2, F3, F7): In a falling, agitated market, the more days in a row a coin's close has stayed below its 200-day mean, the larger its rise over the next 5 days.
- `103-03.b1.e2_falling-agitated-stretch-age` (from F1, F2, F3, F5): In a falling, agitated market, the more days in a row the coin has spent in that falling, agitated state, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

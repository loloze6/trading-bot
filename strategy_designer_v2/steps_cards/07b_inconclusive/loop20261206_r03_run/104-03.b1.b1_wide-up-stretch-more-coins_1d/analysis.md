---
line: 7.b inconclusive
backtest: 104-03.b1.b1_wide-up-stretch-more-coins_1d
idea tested: 104-03.b1.b1_wide-up-stretch-more-coins
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 3
cost: 0.5771 USD
---
## Findings
- **F1:** On the explore half, the tested signal shows no slope at all. Regressed on the forecast, the 5-day excess return has a slope of -0.00055 (t -0.25) over 192 grid cases with forecast > 0. The raw 3-day range ratio, on up-3-day cases in rising agitated markets, gives a slope of -0.0054 (t -0.51, 161 cases). So step 5's positive t of 1.73 over 444 cases comes mostly from the windows not shown here.
- **F2:** The return does not grow with the 3-day range ratio. By forecast quartile, the 5-day excess return is +1.6 %, +1.6 %, +2.9 % and +0.4 %. The widest quintile of the ratio (mean 3.22) gives only +0.8 %, against +3.7 % for the middle quintile (ratio 1.55).
- **F3:** The signal is drowned by the latest single day's range, which works the other way. Regressing the 5-day excess on the 3-day ratio together with the largest single-day range in those 3 days gives:
- **F4:** The share of the stretch that spans several sessions predicts the rise clearly and in a graded way. This share is the 3-day high-to-low range divided by the widest single day's range inside it. Its slope on the 5-day excess return is 0.104 (t 2.78, 161 cases), and it holds at 3 days (t 2.05) and 10 days (t 2.35, 155 cases). By quartile of this share, the 5-day excess return is -0.6 %, -0.1 %, +0.9 % and +5.9 %, and the 10-day excess return is +0.7 %, -1.1 %, -0.9 % and +10.2 %.
- **F5:** This multi-session share has a positive slope on every coin with at least 10 cases: ATOM t 0.12, BCH 0.40, BTC 0.79, ETH 1.94 and ZEC 1.53. By year it is mixed: 2016 t 2.45, 2021 t 3.25, 2019 +0.81, but 2017 -0.56 and 2020 -1.49.
- **F6:** Cost is not what blocks the idea. Per case, the total move of +1.68 % is 5.1 times the 0.33 % cost of a trade, and the unusual move of +0.98 % is 3.0 times it. The test already used all 19 coins and folds A to D, so the same idea cannot be run on more data.

## Ideas
- `104-03.b1.b1.b1_multi-session-stretch-lifts-rise` (from F3, F4, F5, F1, F2): In a rising, agitated market, when a coin's close is higher than it was 3 days ago, the more its high-to-low range over those 3 days exceeds the widest single day's range within them, the larger its rise over the next 5 days.
- `104-03.b1.b1.b2_multi-session-stretch-ten-day-rise` (from F4, F3, F6): In a rising, agitated market, when a coin's close is higher than it was 3 days ago, the more its high-to-low range over those 3 days exceeds the widest single day's range within them, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

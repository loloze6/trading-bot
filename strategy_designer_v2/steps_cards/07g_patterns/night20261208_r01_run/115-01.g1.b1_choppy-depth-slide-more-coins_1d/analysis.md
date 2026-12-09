---
line: 7.g patterns
backtest: 115-01.g1.b1_choppy-depth-slide-more-coins_1d
idea tested: 115-01.g1.b1_choppy-depth-slide-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4219 USD
---
## Findings
- **F1:** In choppy bars, depth below the 30-day closing high (in units of the 30-day swing) predicts the 10-day excess return on the non-overlapping grid, with a slope t of 3.67 over 185 cases on 86 days; the forecast itself gives t 2.97. It holds in both halves of the shown windows (w1-13: t 2.79, 87 cases; w14-18: t 2.33, 98 cases), but the full verdict over every window read only t 1.26, so the hidden windows are weaker.
- **F2:** The effect sits at the deep end. The deepest fifth of choppy cases has a mean excess of -7.7 % (t -2.28, 26 days, 47 cases), the second fifth -5.8 %, while the middle-to-shallow fifths are +1.7 %, -0.0 % and +0.6 %.
- **F3:** Inside choppy, the depth slope is clearest in calm bars (t 2.75, 75 cases) and weaker in agitated ones (t 1.36, 68 cases). The deepest calm fifth falls -8.9 % against -5.1 % for the deepest agitated fifth.
- **F4:** In falling markets the same depth carries no fall: calm t 0.91 over 144 cases, agitated t -1.30 over 58 cases, and the deepest falling fifth is only -1.0 %. This matches the brief's claim.
- **F5:** The book does not track the effect. Its short is almost as large in the third depth fifth as in the deepest (mean position -0.62 against -0.72), where it lost 3.7 % per 10 days on a +5.4 % rise. In the deepest fifth it gained only +2.4 % on a -4.7 % move, so shorts carried into middle depths eat the deep-end gain.
- **F6:** The book's losses are concentrated in ZEC (summed coin-day return -1.61) and LTC (-0.60), while BCH gained (+0.27). Overall it ran at Sharpe -0.83 and -46.3 % a year.
- **F7:** Rising markets show the same depth gradient (calm t 2.89, agitated t 1.95; deepest fifth -6.9 % against +8.2 % nearest the high). This repeats the held rising "nearness to high" family (034-01, 110-03.e2.e1), so it is not a discovery.
- **F8:** The idea's size cannot be told from zero: the unusual move is -0.88 % per case (t -1.08, 405 days). The total move of -2.41 % is 8.0 times the 0.30 % cost of a trade, mostly from the coins' normal drift.

## Ideas
- `115-01.g1.b1.g1_calm-chop-deep-slide` (from F1, F2, F3, F5): In a choppy, calm market, the further a coin's close sits below its highest close of the past 30 days, measured in units of its own typical 30-day daily swing, the larger its fall over the next 10 days. The fall grows faster than the depth, so the deepest closes carry most of it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

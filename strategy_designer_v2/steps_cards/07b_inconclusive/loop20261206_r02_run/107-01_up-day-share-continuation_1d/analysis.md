---
line: 7.b inconclusive
backtest: 107-01_up-day-share-continuation_1d
idea tested: 107-01_up-day-share-continuation
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.3581 USD
---
## Findings
- **F1:** The steadiness carries nothing once the size of the past rise is held equal. On the in-regime 10-day grid (114 non-overlapping cases), the slope of the excess 10-day return on the 20-day up-close share has t 1.68 alone but only t 0.35 when the 20-day return is in the regression. The 20-day return alone has t 2.38, and the two measures are correlated at 0.59. This is the brief's third falsifier.
- **F2:** The share stripped of the past rise (its residual on the 20-day return) shows no gradient on the next 10 days. Its quartiles average +0.96 %, +1.32 %, +0.56 % and +2.39 % excess, small and not monotone. In the raw share quartiles, all the gain sits in the top one (+6.0 % excess), and that quartile also has the largest 20-day rise (+29 %, against -4 % in the lowest).
- **F3:** The idea's own measured size is nil. Its unusual move is -0.10 % per case over 10 days (t -0.07, 165 days, 207 cases), a strength of -0.001 of the coin's usual 16.91 % move. The book's +1.62 % total move per case is the coin's normal drift (+1.72 %), not the signal.
- **F4:** The effect is mixed across coins, with share slopes of opposite sign. XRP has t +2.95 over 9 cases and LTC t +1.91 over 12, while BCH has t -2.62 over 6 and ZEC t -0.06 over 10. BTC (t 0.96, 37 cases) and ETH (t 0.59, 35 cases) are weak.
- **F5:** No horizon rescues it once the trend is accounted for. Controlling for the 20-day return, the share's t is 0.18 at 5 days (231 cases), 0.35 at 10 days and 0.12 at 20 days (54 cases).

## Ideas
- No ideas: The theme's effect is not in the data, because what predicts the next days in rising calm markets is how far the coin has risen, not how steadily (F1, F2, F3). That is the brief's own third falsifier. The surviving effect, the size of the 20-day rise, is a different situation from the brief's theme.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

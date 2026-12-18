---
line: 7.g patterns
backtest: 133-01.c1.c1.g1.b1.b1.b1_laggards-follow-more-coins_1d
idea tested: 133-01.c1.c1.g1.b1.b1.b1_laggards-follow-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4683 USD
---
## Findings
- **F1:** In rising markets, laggards on the 3-day grid moved the market's way by +1.55 % over 3 days (855 cases, 437 days, t 2.55), against +0.75 % for leaders (575 cases, t 0.87). Their move relative to the other coins was only +0.33 %, and the t could not be computed. So the laggards' gain is mostly the market's own continuation, not a gap closing by the coin moving.
- **F2:** Across all regimes, the coin's move relative to the market after a lag never stood out. No regime-by-lag cell reached |t| 2 on the relative move (largest: falling unknown laggards +0.77 %, t 1.86). Laggards in the narrowest-breadth quartile showed +0.59 % (t 1.96), which is the opposite of the brief's "broader move, more catch-up".
- **F3:** The rising-laggard effect is not cleanly graded by the market move's size. By quartile of the scaled 3-day market move, the mean was +1.71 % (t 0.87), −0.09 % (t −0.10), +2.58 % (t 2.55) and +2.50 % (t 2.26).
- **F4:** The rising-laggard gain rests mostly on 2021: +3.91 % (273 cases, 88 days, t 2.43). The other years were mixed: 2016 −0.42 %, 2017 +1.51 %, 2018 −0.96 %, 2019 +1.89 %, 2020 −0.49 %, all with |t| under 1.7.
- **F5:** The other cells near or above |t| 2 are isolated among about 80 cells looked at, so none stands out from chance:
- **F6:** Some angles showed nothing beyond noise:
- **F7:** The book's best and worst decile days both followed large scaled market moves. The mean scaled move was 0.71 before the best decile (+6.0 % a day) and 0.57 before the worst (−5.0 %), against about 0.1 in the middle deciles. The book's tails are the market's large moves taken either way, not a timing edge.

## Ideas
- No ideas: Across the regimes, market directions, breadth, move sizes, 10-day lags, weekdays, volatility levels and the book's tails, no pattern stands out from chance given how many angles were read. The brief's own claim, that the coin closes the gap by moving against the market, shows no reliable relative move anywhere (F1, F2).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

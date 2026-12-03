---
line: 7.c no effect
backtest: 102-01_long-lower-shadow-rise_1d
idea tested: 102-01_long-lower-shadow-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4376 USD
---
## Findings
- **F1:** In choppy calm markets the long lower shadow is not followed by a rise over the plan's 3 days: grid cases with a shadow of at least 0.5 of the 20-day average range give +0.08 % excess (t 0.05, 22 cases, 17 days), every such signal thinned to one per 3 days gives +0.14 % (t 0.18, 57 cases, 44 days), and the verdict reads +0.06 % (t 0.12, 353 cases, 241 days).
- **F2:** The rise is not graded by shadow length. Over 146 choppy calm 3-day grid cases the Spearman correlation of shadow length with excess return is -0.002 (p 0.98). The shadow bins are flat or negative: at 3 days the 0.5–0.75 bin gives -2.07 % (t -1.12), and at 5 days the 0.15–0.3 bin gives -4.65 % (t -2.40) while the shortest bin, 0–0.15, gives +1.77 %.
- **F3:** What small effect there is sits in the first day and fades with the horizon. Thinned long-shadow signals in choppy calm give +0.66 % excess over 1 day (t 1.07, 80 cases, 62 days), +0.56 % over 2 days (t 0.64), +0.14 % over 3 days, -0.93 % over 5 days and -1.44 % over 10 days.
- **F4:** The shadow works only after a fall. In choppy calm, days with a shadow of at least 0.3 of the 20-day range that end a 5-day fall of more than 3 % are followed by +1.88 % excess over 2 days (t 1.70, 36 cases, 32 days). The same shadow after a flat 5 days gives -3.89 % (t -1.33, 17 cases), and after a 5-day rise +0.59 % (t 0.48, 35 cases).
- **F5:** Shadows of at least 0.3 that pierce the prior 20-day low lean the same way as F4: +1.82 % over 2 days (t 0.87, 16 cases), against -0.13 % (t -0.14, 68 cases) for those that stay above it.
- **F6:** Choppy calm itself drifts below the coins' average at every horizon, for example -0.43 % over 3 days (t -0.41, 146 cases) and -3.34 % over 10 days (t -1.34, 46 cases). The long shadow is no better outside the regime: +0.65 % over 3 days in all regimes (t 0.52, 150 cases).
- **F7:** The book's 113 trades net +2.10 % each (t 2.44), but the gain is concentrated in XRP (+5.51 % over 31 trades) and ZEC (+5.44 % over 13), while BCH loses -0.66 % over 31 trades. This is a few coins' moves, not a graded shadow effect, as F1 and F2 show.

## Ideas
- `102-01.c1_hammer-after-short-slide` (from F4, F5, F3, F2): In a choppy, calm market, a day with a long lower shadow against the coin's average daily range over the past 20 days, closing a fall over the past 5 days, is followed by a rise over the next 2 days; the deeper that 5-day fall and the longer the shadow, the larger the rise.
- `102-01.c2_lower-shadow-next-day-rise` (from F3, F1): In a choppy, calm market, a day whose lower shadow is long against the coin's average daily range over the past 20 days is followed by a rise over the next day; the longer the shadow, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

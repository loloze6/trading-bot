---
line: 7.c no effect
backtest: 133-04_broken-tested-high-runs-up_1d
idea tested: 133-04_broken-tested-high-runs-up
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4311 USD
---
## Findings
- **F1:** For breaks above a past swing high, the further move shrinks as the high's touch count rises, and the decline grows with the horizon. The slope of the excess return on the touch count is -1.24 % per touch at 5 days (t -0.54, 181 cases), -8.64 % per touch at 10 days (t -2.46, 101 cases) and -22.2 % per touch at 20 days (t -3.00, 51 cases; Spearman -0.32). This is the opposite of the idea's grading and matches step 5's slope sign (-1.97e-06).
- **F2:** Breaks of a high that had held only once run on strongly. The mean excess return is +15.2 % at 10 days (median +5.0 %, t 2.62, 79 cases on 57 days) and +26.2 % at 20 days (median +9.9 %, t 3.32, 40 cases on 30 days, 67.5 % above 0). Breaks of highs touched 3 or more times give only +9.3 % at 20 days, with a median of -1.5 % (t 0.55, 7 cases) and 42.9 % above 0.
- **F3:** The tested side, breaks of highs touched 3 or more times, shows no reliable further rise at 5 days. In the rebuilt cases the mean excess is +7.4 %, but the median is -1.7 %, only 47.8 % of cases are positive, and t is 1.06 on 23 cases. This agrees with step 5's +0.46 % unusual move (t 0.78, 578 cases).
- **F4:** In mirror, a close below a much-tested past low keeps falling, and more so with more touches. For lows touched 3 or more times, the excess fall beyond drift is +5.75 % at 10 days (median +5.2 %, t 1.16, 72 % of cases) and +11.75 % at 20 days (median +15.7 %, t 1.69, 83 % of 12 cases). The slope of the further fall on the touch count is +7.4 % per touch at 20 days (t 2.10, 66 cases; Spearman +0.24).
- **F5:** Breaks of seldom-tested lows (1 to 2 touches) snap back rather than run on, most clearly in a choppy trend. In the choppy trend the 10-day excess move in the break's direction is -6.6 % (t -2.16, 35 cases). Over all regimes, breaks of lows touched twice show -4.1 % at 5 days (t -2.02, 55 cases). This is the contrast the brief predicts between much-tested and seldom-tested levels.
- **F6:** Up-breaks pay most in a rising trend. All up-breaks give +8.2 % at 5 days in a rising trend (t 1.72, 89 cases), against +3.1 % in falling (t 1.61) and +1.4 % in choppy (t 0.90). Per case, the 20-day moves in F2 and F4 are tens of times the 0.33 % cost of a trade.

## Ideas
- `133-04.c1_broken-tested-low-keeps-falling` (from F4, F5): When a coin closes below a low it had bounced from several times over the past 90 days, it keeps falling over the next 20 days, and the more often that low had held before, the larger the further fall.
- `133-04.c2_fresh-high-break-runs-up` (from F1, F2, F3, F6): When a coin closes above a high it had turned down from over the past 90 days, it keeps rising over the next 20 days, and the fewer times that high had held before, the larger the further rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

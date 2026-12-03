---
line: 7.g patterns
backtest: 103-01.g1.b2.d2_wide-day-five-day-lift_1d
idea tested: 103-01.g1.b2.d2_wide-day-five-day-lift
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4051 USD
---
## Findings
- **F1:** The best structured pattern is that the range-multiple effect decays with horizon. In choppy calm bars, the Spearman correlation of the day's range multiple with the coin's excess forward return is positive at 3 days on every one of the 3 grid phases (mean 0.138, from 0.101 to 0.177). At 5 days it is unstable across the 5 phases (mean 0.075, from -0.056 to 0.269), and at 10 days it is gone (mean 0.013, from -0.454 to 0.339). The per-phase rho at 3 days implies a t of only about 1.4 to 2.4, so this does not clearly stand out from chance.
- **F2:** On the 5-day phase-0 grid (88 cases, which turns out to be the best of the five phases), the two narrowest range quintiles are followed by excess returns of -3.68 % and -4.56 % (t -1.78 and -1.94; 18 and 17 cases). The two widest are followed by +2.24 % and +0.92 %. The widest-minus-narrowest t is 2.00, Spearman is 0.269 (p 0.011), and the day-pooled OLS t is 2.15 on 57 days. This supports the brief's ordering, but on a phase that F1 shows was favourable.
- **F3:** The day's direction adds nothing reliable to its width, as the brief says. The close-location Spearman is 0.135 (p 0.165), and the width-times-close-side term has a day-pooled t of 0.68 against 2.15 for the width alone. The one-day return correlates slightly negatively at every horizon (mean rho -0.072, -0.066 and -0.051 at 3, 5 and 10 days).
- **F4:** The book is already graded on the width but its move does not cover the cost. The mean position rises from 0.431 (narrow tercile) to 0.577 (mid) and 0.782 (wide), yet the total move per case is +0.26 % against a 0.35 % trade cost (0.7 times). The book's Sharpe is 0.34 and its Calmar 0.036.
- **F5:** No other angle stood out among about 10 looked at.

## Ideas
- `103-01.g1.b2.d2.g1_wide-day-three-day-lift` (from F1, F2, F3, F4): In a choppy, calm market, the larger a day's high-to-low range as a multiple of the coin's average daily range of the past 20 days, the larger the coin's rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.b inconclusive
backtest: 103-01_wide-day-range-rise_1d
idea tested: 103-01_wide-day-range-rise
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2405 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but falls short of the bar, and it is thin: the day-clustered slope t is +1.62 on 257 day-cases (157 with forecast > 0), and the supporting check passes (+0.44 % mean excess over 5 days); in the explore half only 5 of the 12 named coins ran (BCH, ETH, XMR, XRP, ZEC), and choppy calm is only 13 % of the coins' days, so the in-regime 5-day grid there holds just 88 cases (slope t +2.14, correlation 0.22).
- **F2:** The grading is present but mostly at the narrow end of the range. On the 5-day grid in choppy calm, the two narrowest quintiles of the day's range over its 20-day mean are followed by -3.68 % (t -1.78) and -4.56 % (t -1.94) excess returns. The two widest are followed by +2.24 % (t 1.01) and +0.92 % (t 0.91). The long-only forecast, clipped at 0, never trades the narrow side, which carries most of the contrast.
- **F3:** The wide-versus-narrow contrast has the predicted sign in all 5 coins on the 5-day grid. ETH: +5.31 % versus -7.20 %. XRP: +1.66 % versus -3.16 %. BCH: +0.57 % versus -2.30 %. ZEC: +1.77 % versus -1.15 %. XMR: -0.62 % versus -4.24 %. Each coin has only 4 to 16 cases per group, so no single coin is significant.
- **F4:** The effect varies by year. In 2020, wide days are followed by +4.96 % over 5 days (t 2.89, 19 cases). In 2021, wide days are followed by -1.15 % (t -1.13, 23 cases), though narrow days fall more that year (-4.12 %, t -2.08). The effect is mixed across periods rather than absent.
- **F5:** The day's own direction does not decide the outcome, as the brief says. In the widest quintile, days that closed down are followed by +1.56 % (t 1.22) and days that closed up by -0.07 %. In the fourth quintile the figures are +2.31 % and +2.14 %.
- **F6:** The idea's size is small against the cost of a trade. The unusual move per case is -0.28 % (t -0.48, 335 days, strength -0.035 of the usual 11.34 % move). The total move is +0.26 %, which is 0.7 times the 0.35 % cost of a trade. More cases are needed before its size can be told from zero.
- **F7:** The 1-day horizon shows the same graded slope in choppy calm (t +2.21, 451 cases, correlation 0.10). The relation is consistent across horizons but only borderline on any one with this few coins.

## Ideas
- `103-01.b1_wide-day-lift-more-coins` (from F1, F3, F6, F7): In a choppy, calm market, the wider a day's high-to-low range against the coin's average daily range of the past 20 days, the larger the coin's rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.c no effect
backtest: 122-02_heavy-volume-multiday-rise-continues_1d
idea tested: 122-02_heavy-volume-multiday-rise-continues
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4069 USD
---
## Findings
- **F1:** Volume did not grade what followed a 5-day rise in a rising market: on the non-overlapping 5-day grid, the slope of the excess 5-day return on the log 5-day/30-day volume ratio is +0.011 (t 0.47, 346 cases), on the 3-day horizon t 0.62 (352), on the 10-day horizon t -0.24 (331), and the one-day volume ratio also shows nothing (t 1.06 at 3 days, 372).
- **F2:** The rise itself carried on whatever the volume: in a rising market, 5-day stretches after a 5-day rise beat the coin's drift by +2.2 % (t 1.69, 476 cases), while those after a 5-day fall lagged by -1.5 % (t -2.18, 415 cases); the step-5 size of the situation was +2.24 % per case (t 2.25, 478 days).
- **F3:** The heaviest volume marked the end of the rise rather than its continuation: the top two deciles of the volume ratio, a 5-day volume about 1.6 times the prior 30-day average or more, lagged the drift by -1.1 % over 5 days, against +7.1 % for deciles 5 to 8 (Welch t -2.11). In an agitated rising market the top quintile lagged by -5.6 % (t -2.46, 25 cases).
- **F4:** The gains in the middle of the volume range rest on a few cases: in volume quintile 4 the mean of +13.0 % falls to +3.6 % without its 5 largest cases (67 cases), and decile medians stay between -6 % and +4 %, so the volume pattern overall is not monotone.
- **F5:** In a rising calm market, the rise did grade the next 3 days, and so did volume on up days: the slope of the 3-day excess return is t 2.06 (Spearman 0.15, 117 cases) on the share of the last 5 days' volume traded on up days, and t 2.37 (Spearman 0.20, 117 cases) on the 5-day rise. Neither held in the agitated market (t 0.03 and 0.42, 191 cases).
- **F6:** The effect is uneven across years and coins: 2017 gave +7.8 % (t 2.61, 63 cases), 2019 gave -4.0 % (t -2.36, 34 cases), and no single coin reaches t 2 (ETH +0.2 %, t 0.16, 97 cases).

## Ideas
- `122-02.c1_up-day-volume-calm-continuation` (from F5, F2, F1): In a rising calm market, when the coin has risen over the last 5 days, the larger the share of those 5 days' volume traded on up days, the larger its rise over the next 3 days.
- `122-02.c2_agitated-heavy-volume-rise-exhaustion` (from F3, F1, F4): In a rising agitated market, when the coin has risen over the last 5 days, the heavier its volume over those 5 days against its own average volume of the prior 30 days, the larger its fall over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

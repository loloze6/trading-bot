---
line: 7.c no effect
backtest: 101-01.b2_deep-slip-ten-day-decline_1d
idea tested: 101-01.b2_deep-slip-ten-day-decline
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4097 USD
---
## Findings
- **F1:** In the explore half, rising calm 10-day grid cases deepen in steps. Slips deeper than about 2.5 usual daily moves below the 20-day highest close were followed by unusual 10-day moves of -7.8 % (n 10, day-clustered t -2.34) and -11.2 % (n 12, t -3.58). Slips of -2.5 to -0.5 usual moves were followed by +2.9 % and +0.5 % (n 27 and 28, t 0.67 and 0.23). Closes at the high were followed by +11.4 % (n 19, t 1.73). So the effect is graded and lives in the deep slips, though each deep bin has few cases.
- **F2:** Measured on the raw slip in usual moves, the regression of the unusual move on the slip in rising calm points the idea's way at every horizon from 5 days up: the deeper the slip, the lower the return. Slope t is +2.31 at 5 days (177 cases), +2.56 at 10 days (86 cases) and +2.73 at 20 days (37 cases). At 3 days it is +1.49 (289 cases). This contrasts with step 5's slope on |forecast|, t -0.64.
- **F3:** The book's forecast is the slip standardised over its own last 60 values, then squared. It is negative on almost every bar: the book is in a position on 90 % of regime days and earns -26.15 bps a day on those days. Its terciles of |forecast| show the effect only in the largest third (unusual 10-day move -5.9 %, n 39). The small and middle thirds rose (+1.3 % and +2.1 %, total moves +4.3 % and +5.4 %). So the book shorted many shallow dips that kept rising with the trend, which explains a Sharpe of -1.30 against a total move per case of -8.3 times the 0.29 % trade cost.
- **F4:** The deep-slip decline belongs to calm markets. At 10 days, deep slips (below -2.5 usual moves) were followed by -9.6 % in rising calm (n 22) and -11.2 % in choppy calm (n 21). They were followed by +1.4 % in rising agitated (n 37) and +13.9 % in falling agitated (n 17). This matches the brief's claim that a deep slip carries news only when swings are small.
- **F5:** In rising calm, the deep third of 10-day slip cases fell more than the shallow ones on every coin with deep cases (8 coins). Deep cases had unusual moves of -4.6 % to -11.9 % (BTC -7.6 % on 6 cases, ETH -11.9 % on 11), while shallow cases were mostly positive. The same held in every year with both groups: 2019 -8.0 % vs -1.8 %, 2020 -11.4 % vs +7.9 %, 2021 -6.7 % vs -4.4 %.

## Ideas
- `101-01.b2.c1_deep-slip-five-day-decline` (from F1, F2, F3, F5): In a rising, calm market, the more usual daily moves (its 30-day standard deviation of daily returns) a coin's close lies below its highest close of the past 20 days, the larger its fall over the next 5 days. The fall comes from slips that are deep against the coin's own usual moves, while shallow pullbacks keep rising with the trend.
- `101-01.b2.c2_deep-slip-three-week-decline` (from F1, F2, F4): In a rising, calm market, the further a coin's close has slipped below its highest close of the past 20 days, measured in its 30-day usual daily moves, the larger its fall over the next 20 days.
- `101-01.b2.c3_absolute-depth-slip-decline` (from F1, F2, F3, F4, F5): In a rising, calm market, the further a coin's close has slipped below its highest close of the past 20 days, counted in its 30-day usual daily moves and not against its own recent slips, the larger its fall over the next 10 days. Slips several usual moves deep fall hardest, and dips under one or two usual moves keep rising.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

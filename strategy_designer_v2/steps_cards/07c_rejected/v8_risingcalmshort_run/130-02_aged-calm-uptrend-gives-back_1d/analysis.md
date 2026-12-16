---
line: 7.c no effect
backtest: 130-02_aged-calm-uptrend-gives-back_1d
idea tested: 130-02_aged-calm-uptrend-gives-back
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3993 USD
---
## Findings
- **F1:** The tested idea points the wrong way. On the plan's own measure, the slope of 20-bar excess return on the calm uptrend's age has t -0.46 over 102 cases on 51 days, against the idea. The oldest third's mean excess is +3.3 %, not below 0. On my 20-bar grid, run age correlates with excess at r +0.29 (26 cases), and at r +0.40 over 40 bars (14 cases).
- **F2:** In rising calm, coins kept rising whatever the age. On the 20-bar grid, the 26 cases rose +12.1 % on average (+4.7 % above their normal drift, t 0.81, half of them up). The idea's size runs against the short: unusual move +2.90 % (t 1.18, 50 days) and total move -0.86 %, against a trade cost of 0.30 %.
- **F3:** The youngest calm uptrends were the weakest, not the oldest, so the brief's own direction (young rises more) is reversed too. Over 20 bars, 0 to 20 days old gave -2.0 % excess (12 cases, t -0.22), 20 to 40 days +8.8 % (8 cases) and 40 to 80 days +8.0 % (4 cases). Over 10 bars the same bins gave -0.9 %, +9.4 % and +0.6 %. Every estimate has a t under 1.2.
- **F4:** The short paid in only one period, so the result is a matter of years, not of age. In window w18 (2021) the 6 cases at 20 bars averaged -23.3 % excess (t -3.87, none up). In 2020 the 19 cases averaged +11.5 % (t 1.82, 63 % up).
- **F5:** Inside rising calm, the market showed continuation, not give-back. The past 5-day return predicts the 10-bar excess (r +0.37, t 2.63, 45 cases; lowest third -0.4 %, highest +8.0 %). Distance below the 20-day high predicts the 20-bar excess (t 1.97, 21 cases; deepest third -4.8 %, nearest +15.9 %). Even the weakest thirds stay close to or above 0 once the coins' +6 to +11 % normal 20-bar drift is added back.
- **F6:** The book lost heavily: Sharpe -1.52, 2.59 below holding's, yearly return -75 % over 3.02 years, Calmar -0.76. It was in a position on 92 % of the days of the regime.

## Ideas
- No ideas: The theme's effect is not in the data. In rising calm markets the age of the calm uptrend gives no fall to short: older states rose as much or more (F1, F3), and the only short-side gains came from one window (F4). The one graded pattern (F5) is momentum, off the theme, and its weakest cases still do not fall in total.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

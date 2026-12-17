---
line: 7.d confirmed, not profitable
backtest: 133-01.c1_lag-rebounds-next-day_1d
idea tested: 133-01.c1_lag-rebounds-next-day
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5873 USD
---
## Findings
- **F1:** The rebound is carried only by the largest lags. Coin-days split into fifths by the size of the standardised lag have next-day excess returns of +0.08 %, -0.01 %, -0.19 % and +0.15 % (all |t| < 0.9) for the four smaller fifths, and +0.45 % (t 1.67, 888 cases, 648 days) for the largest. The book still holds the small lags (mean allocation 0.06 to 0.38 in the four smaller fifths), so it is in a position on 54 % of coin-days and trades 0.45 times a day. Per case the total move is +0.21 % against a 0.34 % trade cost, and a rebuilt book net of that cost has a Sharpe of 0.12 and a Calmar of about 0.
- **F2:** The strong-lag rebound is concentrated in a rising market. With lag z below -1, next-day excess return is +1.35 % (t 2.90, 268 cases, 218 days; raw +1.76 %, about five times the cost) in a rising trend, against -0.32 % (t -0.80, 241 cases) in a falling one and +0.62 % (t 1.10) in a choppy one. Inside the rising trend it is graded: +1.71 % (t 1.82) for z below -1.5, +1.19 % (t 2.34) for z from -1.5 to -1, and -0.04 % to +0.31 % for the milder lags.
- **F3:** The rising trend alone does not earn this. On all lag days in a rising trend the excess is +0.21 % (t 0.66, 2063 cases), and on lead days -0.08 % (t -0.25). So the rising-market condition only selects where the idea's own signal pays, and is not an effect of its own; it fits the brief's theory that a lag in a market that is not being sold wholesale is idiosyncratic flow that gets absorbed and reverts.
- **F4:** The failed Calmar comes from a long bear stretch. The deepest fall of the book is -32.0 % over 403 days starting in w6, while the coins fell 0.47 % a day on average. The book lost before costs in 2018 (-5.1 bps a bar, timing -8.4 bps), and strong lags in a falling trend do not rebound (-0.32 %, F2). Being long lagging coins in a falling market is what the falls hold.
- **F5:** The market's own fall day is mostly a separate effect, not a repair. Lag days on which the market fell return +0.59 % (t 1.89, 2320 cases), and those on which it rose -0.38 % (t -1.93). But all coins on the lowest fifth of market days return +0.96 % (t 2.17), close to the +1.21 % of lagging coins on those days. Filtering the book to market-down days alone still nets only a Sharpe of 0.21 and a Calmar of 0.05 after costs.
- **F6:** A longer hold adds nothing reliable. On the non-overlapping 3-day and 5-day grids, lags with z below -1 give an excess of +0.03 % (t 0.03, 240 cases) and +1.28 % (t 0.85, 156 cases), so the information lies in the next day.

## Ideas
- `133-01.c1.d1_rising-market-lag-rebounds-next-day` (from F1, F2, F3, F4, F6): In a rising market, when a coin's one-day return falls short of the crypto market's average one-day move, the coin rises over the next day, and the further it fell behind the market that day, relative to its usual gap, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

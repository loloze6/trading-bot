---
line: 7.c no effect
backtest: 133-05.g3.d3.b1.b1_outsized-rise-uptrend-agitated_1d
idea tested: 133-05.g3.d3.b1.b1_outsized-rise-uptrend-agitated
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3945 USD
---
## Findings
- **F1:** The tested situation shows no follow-through: the plan's pooled slope of the 5-day excess return on the forecast is -0.0019 (t -1.89, 423 cases), and the unusual move per case is -0.00 % (t -0.00 over 547 days). My replication on agitated bars with a positive 20-day return and an up day also points the wrong way: -3.15 % excess per standard deviation of the day's rise over 5 days (t -1.62, 116 non-overlapping cases).
- **F2:** The same situation follows through in calm markets instead. Up days with a positive 20-day return give +3.90 % per standard deviation over 5 days (t 2.50, 96 cases). All calm up days give +2.80 % (t 2.37, 192 cases), and all calm bars give +1.64 % (t 3.26, 446 cases). This is the opposite of the idea's claim that agitated markets carry ten times more follow-through.
- **F3:** What the market does at short range is reverse the last day's move. The next-day excess return falls with the scaled daily move in every agitation state: -0.32 % per standard deviation when agitated (t -2.30, 2,128 cases), -0.30 % when calm (t -3.07, 2,265 cases) and -0.52 % when unknown (t -2.51, 952 cases).
- **F4:** In agitated markets the reversal comes from falls, not rises. On down days the slope is -0.73 % per standard deviation the next day (t -2.12, 1,018 cases) and -2.36 % over 3 days (t -2.47, 315 cases). On agitated up days it is only -0.09 % the next day (t -0.33, 1,109 cases). So a larger outsized fall is followed by a larger rebound.
- **F5:** The agitated next-day reversal is uneven across periods and coins. It is strongest in 2020 (t -3.07, 628 cases), in the choppy trend (-0.67 % per standard deviation, t -2.24, 534 cases) and on XMR (t -2.47, 351 cases). Rising-trend bars show it only weakly (t -0.99, 1,272 cases).
- **F6:** The tested long bet on agitated outsized rises is unstable by year. Rises above 1.5 standard deviations lost -5.41 % in excess over 5 days in 2020 (t -2.02, 7 cases) and gained +4.26 % in 2021 (t 0.59, 11 cases).
- **F7:** The book's profit is the coins' drift, not the idea. The total move per case is +0.57 % against a 0.32 % trade cost, while the unusual move is 0. The book's Sharpe beats holding's by only 0.05.

## Ideas
- `133-05.g3.d3.b1.b1.c1_agitated-outsized-fall-rebounds` (from F4, F3, F5): In an agitated market, the larger a coin's last daily fall compared with its daily moves over the last 20 days, the more the coin's price rises over the next 3 days.
- `133-05.g3.d3.b1.b1.c2_calm-outsized-rise-follows-through` (from F2, F1, F6): In a calm market, the larger a coin's last daily rise compared with its daily moves over the last 20 days, while its 20-day return is positive, the more the coin's price rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

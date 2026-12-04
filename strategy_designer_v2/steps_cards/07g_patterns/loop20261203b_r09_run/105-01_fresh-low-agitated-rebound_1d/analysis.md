---
line: 7.g patterns
backtest: 105-01_fresh-low-agitated-rebound_1d
idea tested: 105-01_fresh-low-agitated-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5241 USD
---
## Findings
- **F1:** The one pattern that stands out is the tested idea's own grading. In falling agitated bars on the 5-day grid, the 5-day excess return falls as the 30-day low ages: day-clustered slope t is -2.11 (68 cases, 31 days). Means by low age are +15.3 % at 0 days (3 cases), +7.3 % at 1-3 days (3), +6.2 % at 4-8 days (9), +4.5 % at 9-15 days (18) and +0.2 % at 16-29 days (35).
- **F2:** The same grading points the same way at every horizon, though none of these is significant alone. The day-clustered slope t on low age is -1.90 at 1 day (348 cases, 167 days), -1.85 at 2 days (170, 81), -1.24 at 3 days (115, 55) and -1.75 at 10 days (33, 15).
- **F3:** It rests on few coins and is uneven between them. LTC carries it (t -2.33 on 23 cases), BTC shows almost nothing (t -0.20 on 27 cases), and BCH and XMR have only 10 and 8 cases.
- **F4:** The forecast only roughly ranks the 5-day excess return. Its top third earns +5.2 % against -0.8 % for the bottom third (Welch t 2.66, 89 cases). The step-5 size on all windows is -0.18 % unusual (t -0.21) and +0.27 % total, which is 0.8 times the 0.34 % cost of a trade.
- **F5:** None of the other angles stands out from chance after about 15 features at 5 horizons:
- **F6:** Among old lows (16-29 days), a down day before the signal is followed by -2.1 % against +6.1 % after an up day. That rests on 25 and 10 cases, which is too few to separate from chance given how many splits were tried.

## Ideas
- No ideas: The only pattern that stands out is the tested idea's own grading by the low's freshness (F1, F2), already under test and too small against the cost per trade (F4). Every other angle (past returns, range position, width, volume, volatility ratio, weekday, book tails, the up/down split among old lows) stays within what chance gives across this many looks (F5, F6).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

# Direction 24, dear: leave out, or lighten, the coins that cost the most (2026-12-24, done)
**Answer: no. Neither rule passes; keep the 25 coins at equal shares.** Two variants, the brief's; rules and mark committed before the draw (dear.py).

Sharpe of the bot's replay at each coin's and year's own cost, 250 USD orders:
| | 2022-24 (decides) | 2022 | 2023 | 2024 | 2025-26 (shown only) |
|---|---|---|---|---|---|
| the bot | 2.11 | 1.28 | 2.20 | 3.02 | 0.71 |
| (a) left out when over 1.5 times the middle coin's cost, quarter before | 2.09 | 1.37 | 2.12 | 2.91 | 0.78 |
| (b) share divided by the cost, half to twice | 2.09 | 1.33 | 2.15 | 2.93 | 0.81 |

- Mark: +0.10, and not lower in more than one year. Found: -0.02 and -0.02, lower in two years each.
- The same shares dealt to coins at random do as well: (a) beats 34 of 100 deals, (b) 42 of 100.
- With 2,500 USD orders (beside, decides nothing): (a) +0.08, one year lower, beats 98 of 100; (b) 0.00. (a) is under the mark there too; it is the one figure to look at again if the orders grow to that size.
- Expected -0.05 to +0.05: as found.

**Why.** Few coins are left out (0 to 2 a quarter to 2024; 2 to 6 from 2025: ZEC, GRT, ALGO mostly): 3.6 % of the money traded in 2022-24. And they were not poorer: before costs they brought 55.6 bps a dollar traded against 32.9 for the others (difference 23 ± 18: not sure, but no sign that they bring less). A few bps of cost weigh little beside that.

## Checks (check.py)
- The leave-out book rebuilt with plain code: 2.09, the same.
- 10,200 books (24 a coin and quarter, 2022-04 to 2026-06), all served. A quarter's average can hang on a few books: ZEC 63.8 bps in 2025Q2 comes from 5 of 23 (its middle book: 16). By the middle book, 12 coin-quarters would change sides. It was the rule as written: not changed after the result.
## Not measured
- January to June 2022: no cost of the quarter before, the bot is unchanged. Fee of 5 bps assumed in 2022 and 2023.
- A rule on the TRADE and not on the coin: skip a trade whose expected gain is under its cost. It needs an expected gain per trade, which the bot does not have; `learning` is the nearest work.
Files: dear.py -> dear.json, cost_by_quarter.csv; check.py -> check.json. Raw books outside git: /root/dear.

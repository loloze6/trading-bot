---
line: 7.d confirmed, not profitable
backtest: 133-05.g3_outsized-day-then-rise_1d
idea tested: 133-05.g3_outsized-day-then-rise
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5437 USD
---
## Findings
- **F1:** The book is long on every day (100 % of days in a position, mean allocation 0.32), and it fails Calmar because of a deepest fall of -47 % in w9, where the coin lost -61.8 bps a day; on the 856 book-days more than 15 % under the peak, the coin averaged -20.9 bps a day against +75.1 bps elsewhere, the share of coins in a falling trend was 57 % against 9 %, and the share agitated was 14 % against 30 %.
- **F2:** The idea's grading lives in the rises, not the falls: among up days the largest third of moves gives an excess 5-day return of +3.70 % (t 2.00, 239 cases) while the largest third of down days gives -0.21 % (t -0.29, 276 cases); the correlation of the scaled move with the excess return is 0.128 on up days against -0.011 on down days, and rises over 1.5 usual moves give +6.9 % (93 cases).
- **F3:** In a calm market the long book trades against the coin, because every bin except the largest rises loses: calm cases without a rise over 1.5 usual moves give -2.68 % excess (t -5.67, 434 cases), and the calm middle third gives -3.0 % (t -3.94); in an agitated market, the same cases without a large rise give only +0.62 % (t 0.94, 439 cases), against +12.3 % with one (29 cases), so agitation alone does not carry the effect.
- **F4:** The falling trend is where the signal fails, at -1.38 % excess over 5 days (t -2.75, 431 cases), with its largest third at -0.66 %; the largest third gives +2.62 % in a rising trend and +2.12 % (t 2.22) in a choppy one.
- **F5:** The tested idea's size is no larger than noise (unusual move -0.18 %, t -0.61, 5229 cases; total +0.62 % against a 0.32 % trade cost), so the book earns the coin's drift and takes its falls; the up-side large cases carry an excess of +3.7 % to +6.9 % per case, more than ten times the cost.
- **F6:** A large rise pays when the coin's 20-day return is already up: the largest third of up days with a rising 20-day return gives +5.0 % excess (t 2.02, 175 cases), graded from +1.5 % for the small third and +0.6 % for the middle third; with a falling 20-day return the same third gives +0.10 % (64 cases).

## Ideas
- `133-05.g3.d1_outsized-rise-then-rise` (from F2, F5): The larger a coin's last daily rise compared with its daily moves over the last 20 days, the more the coin's price rises over the next 5 days.
- `133-05.g3.d2_agitated-outsized-rise-continues` (from F1, F3, F2): In an agitated market, the larger a coin's last daily rise compared with its daily moves over the last 20 days, the more the coin's price rises over the next 5 days.
- `133-05.g3.d3_outsized-rise-in-uptrend` (from F6, F4, F1): The larger a coin's last daily rise compared with its daily moves over the last 20 days, while its 20-day return is positive, the more the coin's price rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

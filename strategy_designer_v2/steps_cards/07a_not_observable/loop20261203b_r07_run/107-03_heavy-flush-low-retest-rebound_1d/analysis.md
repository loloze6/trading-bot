---
line: 7.a not observable
backtest: 107-03_heavy-flush-low-retest-rebound_1d
idea tested: 107-03_heavy-flush-low-retest-rebound
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3572 USD
---
## Findings
- **F1:** The idea's regime is rare in this record: choppy agitated covers 11.6 % of the explore half's bars (514 coin-days on the 5-day grid's regime cells), and only 3 of the 40 grid cells with a light retest near the 30-day low fall inside it.
- **F2:** Inside the regime the situation is very sparse: one grid case per 40 regime grid cells, or per about 171 regime coin-days (LTC 2 cases, ZEC 1, ETH, XMR and XRP 0). At that rate the plan's 30 case-days need about 5,100 regime coin-days, against the 21 case-days and 22 cases the whole test found.
- **F3:** The record is thin in coins and years. Only 5 of the brief's 12 coins ran: ETH, LTC, XMR, XRP and ZEC. Several start late in the explore half: ETH from w8, XMR and ZEC from w12, XRP from w13. Per window the regime holds 0 bars in w5 to w9 and w12, so the regime's days come from a few windows only.
- **F4:** The situation itself is not rare outside the regime. 45 bars across all regimes match it (40 grid cases), versus 3 inside, mostly in falling calm (17 grid cases). So the count is limited by the regime and the coin coverage, not by the volume and low rule.
- **F5:** The outcome varies widely from case to case. The 5-day returns of the grid cases have a standard deviation of about 11 % (falling calm 0.113, choppy unknown 0.114), the same as the coin's usual 5-day move of 11.22 %. The test's mean unusual move of -1.21 % has a t of -0.54 over 21 days, so many cases are needed before any sign can be read.

## Ideas
- `107-03.a1_heavy-flush-retest-all-coins` (from F1, F2, F3, F4, F5): In a choppy, agitated market, when a coin comes back on lighter volume to the area of its past 30 days' low without closing well below it, the price rises over the next 5 days. The heavier the volume of the day that made the low, compared with the coin's average daily volume over the 20 days before it, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 087-02.b1_near-high-fade-ten-days_1d
idea tested: 087-02.b1_near-high-fade-ten-days
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3647 USD
---
## Findings
- **F1:** In the falling agitated regime the coins rose more than their usual drift, not less: on non-overlapping cases the unusual move was +1.29 % over 3 days (t 2.30, 120 cases), +2.25 % over 5 days (t 2.03, 72 cases) and +4.51 % over 10 days (t 1.65, 37 cases), and 61 % of 3-day stretches in the regime ended higher. The regime held only 0 % to 10.7 % of each coin's days.
- **F2:** The book's 27 trades were all short and lost on every coin: mean net -9.87 % (median -11.32 %), with win shares of 0 % to 33 % (ZEC -17.8 % over 6 trades, BTC -8.0 % over 12, XMR -6.6 % over 6, ATOM -8.1 % over 3). Being in a position did not pick worse days than being out: the next day's return was +0.63 % over 147 in-position bars against +0.74 % over 216 flat bars.
- **F3:** Nearness to the 30-day closing high does not grade the next move in this regime. The rank correlation of the gap with the unusual move was -0.021 over 3 days (p 0.83), -0.016 over 5 days (p 0.89) and -0.198 over 10 days (p 0.26, 34 cases). Closes within one swing of the high rose +0.97 % over the next 3 days (26 cases), against +2.92 % for closes more than four swings below it (30 cases), with no steady order between the bins.
- **F4:** None of the other situations tested gives a short-side grading that stands out from chance across the 27 correlations read. The situations were distance from the 30-day low, the 1-, 5- and 20-day scaled moves, the volatility ratio, the day's range, the close's place in the day, volume and the weekday. The smallest p was 0.097 (distance from the 30-day low over 3 days, rho +0.159, in the long direction). Every quartile of the prior 3-day move was followed by a mean rise, from +1.09 % to +3.67 %.

## Ideas
- No ideas: In these falling agitated coin-days, every short-side angle examined shows no graded fall that stands out from chance; the only clear pattern is a rise (F1), which this short-only research cannot use. The angles were nearness to the month's high, distance from the low, recent moves, volatility, range, close location, volume, weekday and the book's own trades.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

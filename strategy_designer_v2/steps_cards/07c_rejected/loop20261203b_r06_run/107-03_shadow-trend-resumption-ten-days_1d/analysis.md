---
line: 7.c no effect
backtest: 107-03_shadow-trend-resumption-ten-days_1d
idea tested: 107-03_shadow-trend-resumption-ten-days
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3951 USD
---
## Findings
- **F1:** Over the plan's 10 days the longest shadows are followed by the smallest rise, not the largest. On the explore half the shadow's slope has t -1.26 (82 cases). The top fifth of shadows (0.62 of the 20-day mean range) has an excess return of -8.6 %, against +4.0 % to +16.5 % for the other four fifths (Welch t -2.59). That top fifth is negative on XMR (-17.9 %), XRP (-21.7 %) and ZEC (-29.8 %), each on 1 to 5 cases, and only +1.1 % on LTC (10 cases).
- **F2:** What the market did instead was rise on every kind of day in this regime, whatever the shadow. The mean excess return over the coin's own drift is +0.2 % at 1 day, +1.2 % at 3 days, +2.0 % at 5 days and +4.1 % at 10 days (t 0.86 to 1.71). At 10 days it is positive on LTC (+5.5 %), XMR (+5.3 %) and ZEC (+2.6 %). So the regime carries a drift, and the shadow adds nothing to it.
- **F3:** The only positive grading on the theme is at 3 days, and it is fragile.
- **F4:** At 3 days the grading lives where the shadow ends a 5-day rise.
- **F5:** The tested size shows the idea does not pay beyond holding the coin. The unusual move per case is -0.62 % over 10 days (t -0.44, 229 days), -2.0 times the 0.31 % cost of a trade. The book's +0.83 % total move per case is the regime's drift of +1.45 %, and the book's Sharpe beats holding by only 0.013.

## Ideas
- `107-03.c1_shadow-within-fresh-run-up` (from F3, F4, F1): In a rising, agitated market, the longer a day's lower shadow against the coin's average daily range over the past 20 days, and the larger the coin's rise over the 5 days before that day, the larger the coin's rise over the next 3 days, as the dip-buyers who absorbed the flush carry the short advance on.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

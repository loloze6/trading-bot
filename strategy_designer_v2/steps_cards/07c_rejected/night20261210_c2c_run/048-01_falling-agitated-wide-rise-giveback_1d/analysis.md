---
line: 7.c no effect
backtest: 048-01_falling-agitated-wide-rise-giveback_1d
idea tested: 048-01_falling-agitated-wide-rise-giveback
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3857 USD
---
## Findings
- **F1:** The giveback is not there: the main measure is +0.000981 (t +0.375 over 541 case days, 1292 cases); the unusual move per case is +0.09 % (t 0.35, 395 days), a strength of 0.019, against a trade cost of 0.31 %; the book's Sharpe is -0.48 and its yearly return -13.6 %.
- **F2:** In falling agitated markets, up days were followed by more rise, not a giveback, and the rise grew with the horizon: the unusual move after an up day was +0.35 % over 1 day (t 1.25, 192 cases), +2.22 % over 3 days (t 2.91, 63 non-overlapping cases, 62 % up) and +4.48 % over 5 days (t 2.74, 34 cases, 76 % up).
- **F3:** The size of the rise times the range did not grade any fall. By product quintile, the next-day unusual move ran from -0.41 % (t -0.70) in the smallest quintile to +0.53 % (t 0.89) in the largest. The slope on the product was +0.0011 (t 0.57, n 192) over 1 day and -0.0041 (t -0.74, n 63) over 3 days. The largest rises on the widest days were followed by +0.49 % (n 48).
- **F4:** The only negative pockets are small and not significant. Small rises on mid or wide days were followed by -0.77 % (n 17) and -0.72 % (n 5). The highest quartile of range per unit of rise was followed by -0.21 % (t -0.40, n 48). The largest upper wicks were followed by +0.02 % (t 0.05), against +1.18 % (t 2.02) for the smallest, with a slope of -0.0073 (t -0.76, n 333).
- **F5:** No coin or window shows a giveback. Over 1 day, ATOM was +1.11 %, BTC +0.10 %, XMR +0.84 % and ZEC -0.13 % (t -0.21). Every window was positive over 1 day. Over 3 days, all four coins were between +1.8 % and +2.6 %, and only w10 was slightly negative (-0.06 %, n 10).
- **F6:** The whole falling agitated market rose after every kind of day, the long side's effect. The unusual move over all days was +0.55 % over 1 day (t 2.42, 333 cases) and +2.33 % over 5 days (t 1.97, 67 cases). The largest fall-times-range down days rebounded +2.25 % the next day (t 2.89, n 28).

## Ideas
- No ideas: In falling agitated markets, up days, and the largest, widest up days among them, were followed by more rise over 1 to 5 days, with no graded fall at any horizon, coin or window (F2, F3, F5). The only negative pockets are tiny and not significant (F4), so the short side of this theme's effect is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 107-03_shadow-trend-resumption-ten-days_1d
idea tested: 107-03_shadow-trend-resumption-ten-days
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3956 USD
---
## Findings
- **F1:** Across horizons in rising agitated bars, the brief's lower shadow (in 20-day mean ranges) gives no consistent sign: the slope t of the excess return on it is -0.26 at 1 day (951 cases), -0.56 at 2 days (466), +1.63 at 3 days (312), -0.13 at 5 days (184) and -1.77 at 10 days (90). The top third by shadow earns -3.8 % over 10 days against +6.8 % for the bottom third, the reverse of the brief's grading.
- **F2:** The tested idea's size is negative and cannot be told from zero: an unusual move of -0.62 % per case over 10 days (t -0.44, 229 days, 364 cases), a strength of -0.037. The book's +0.83 % total move per case is the coin's drift of +1.45 % and not the shadow.
- **F3:** The book's small positive Sharpe (0.445) is mostly holding the coin in a rising market: its Sharpe beats holding's by only 0.013, and it fails on Calmar (0.16 against 0.75 needed).
- **F4:** The one pattern near significance in this regime is short-term continuation. The scaled 3-day and 5-day return, and nearness to the 20-day high, predict the next 2 to 5 days' excess return:
- **F5:** F4 is not robust enough to stand alone. It came from about 60 signal-horizon readings, so a best t of 2.75 is near what chance gives. Its slope by window changes sign: at 3 days, w5 and w15 are negative while w16 and w17 are positive. Most cases come from LTC, 150 of 304.
- **F6:** Next-day returns after a scaled one-day move show only a weak reversal. The 4th quintile is followed by -0.83 % excess (t -1.65, 188 cases), and the yearly signs are mixed (2018 to 2021). Weekday next-day means peak on Monday at t 1.92 across 7 groups. Neither stands out from chance.

## Ideas
- No ideas: The brief's lower-shadow effect is not in the data at any horizon (F1, F2), and the only pattern near significance, short-term continuation near the 20-day high (F4), does not stand out after the many angles read (F5); it also repeats ideas the regime map already holds in rising agitated long (034-01 nearness to high, 034-01.e1 breakout distance, 038-02 range scaled continuation, 103-02.d1.e2 twenty-day strength), so it is not a discovery.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

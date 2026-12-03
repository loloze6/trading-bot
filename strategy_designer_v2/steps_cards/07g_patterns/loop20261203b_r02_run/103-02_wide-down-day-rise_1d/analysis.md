---
line: 7.g patterns
backtest: 103-02_wide-down-day-rise_1d
idea tested: 103-02_wide-down-day-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4472 USD
---
## Findings
- **F1:** In choppy calm bars on the 5-bar grid (88 cases), the day's range against its prior 20-day mean range ranks with the next 5-day excess return (Spearman rho 0.30, p 0.005; slope 5.7 % per unit of log range ratio, t 2.88). The slope stays positive without w18 (t 2.67) and on 4 of 5 coins (rho 0.40, 0.45, 0.23 and 0.22 on BCH, ETH, XMR and XRP; ZEC -0.05 on 8 cases).
- **F2:** The grading is lopsided by quartile of range ratio over 5 days: the two narrow quartiles (median ratio 0.62 and 0.87) give -3.7 % (t -1.87) and -3.9 % (t -1.55) excess, and the two wide quartiles (median 1.21 and 1.69) give +2.2 % (t 1.15) and +1.3 % (t 1.42). Over 10 days the narrowest tercile gives -10.3 % (t -3.30, 15 cases). The effect is mostly "narrow days lag", not "wide days jump".
- **F3:** The pattern is fragile to the choice of grid. On the four other 5-bar grid offsets the slope keeps a positive sign but loses its significance (t 1.07, 0.58, 0.71, 0.04, about 85 cases each). On the 10-bar offsets it swings both ways (t from -2.30 to +1.77). After the many angles looked at, it does not clearly stand apart from chance.
- **F4:** The positive slope shows only in calm markets and in none of the agitated ones. On the 5-bar grid it is t 2.88 in choppy calm, t 2.40 in falling calm (105 cases) and t 2.12 in rising calm (98), against t -0.43, -0.01 and -0.41 in choppy, falling and rising agitated (86, 67 and 151 cases). This fits the brief's reason that a wide day carries a signal only in a quiet market.
- **F5:** The day's own direction adds little. Within choppy calm the slope is t 3.21 on down days (53 cases) and t 0.67 on up days (35). Among wide days (ratio above 1), down days give +2.3 % (t 1.90, 27 cases) and up days +0.9 % (t 0.45, 15). The 1-day return alone does not rank the 5-day return (rho -0.03, p 0.75).
- **F6:** Other bar features do not rank the 5-day excess return in choppy calm (88 to 108 cases each). The close's place in the day's range has rho 0.13 (p 0.16), the 5-day range average -0.09, volume against its 20-day mean 0.08 (p 0.46), and the 20-day drawdown 0.08 (p 0.48). The weekday split (14 to 17 cases a day) and the window split show nothing beyond noise.
- **F7:** The tested book's cases, wide down days only, gave an unusual move of -0.02 % (t -0.02, 370 cases) against a cost of 0.35 % a trade. Within choppy calm, the 5-day excess return differs from the 5-day grid's overall mean of -1.0 % (t -0.85, 108 cases) mainly through narrow days (F2). A long book gated on wide days alone takes the flat part of the spread, while the graded spread between narrow and wide days (about 5 to 6 % over 5 days) is far above the cost.

## Ideas
- `103-02.g1_calm-chop-width-graded-rise` (from F1, F2, F4, F5, F7): In a choppy, calm market, the next 5 days' return grows with how wide the day's high-to-low range is against the coin's average daily range of the past 20 days, whichever way the day closed. The narrowest days come before the weakest 5 days and the widest days before the strongest.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 133-04.b2.b1_down-volume-share-more-coins_1d
idea tested: 133-04.b2.b1_down-volume-share-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4234 USD
---
## Findings
- **F1:** The tested signal points the wrong way. Within each coin, rising-calm 5-day grid cases in the lowest tercile of 10-day down-day volume share (62 cases, 46 days) were followed by an excess 5-day return of +3.09 % (t 1.61). The highest tercile (64 cases, 46 days) was followed by −0.21 % (t −0.14), a high-minus-low difference of −3.30 % (Welch t −1.43). Heavier down-day volume did not come before falls, which matches step 5's t of +0.128.
- **F2:** The book cannot pay at this size. Per case the total move in the short direction is −1.36 % (−4.5 times the 0.30 % trade cost), and the unusual move is −0.65 % (t −1.04, 289 days). The coins rose after the signal, so the book's Sharpe is −1.86 and its yearly return −47.8 %.
- **F3:** Over 3 days, the 5-day down-volume share leans toward the brief's direction, but only weakly. The Spearman correlation with the excess 3-day return is −0.149 (p 0.007, 329 cases): the low tercile is followed by +1.44 % (t 1.49) and the high tercile by −0.59 % (t −0.75). The same measure gives −0.077 (p 0.28) over 5 days and −0.003 (p 0.91) over 1 day, so it does not hold across horizons. Against the roughly 50 comparisons made in rounds 1 and 2 it does not stand out from chance.
- **F4:** Scaled one-day returns switch sign across horizons, so they are not a stable pattern. A larger scaled up day comes before a lower excess return over 1 day (rho −0.090, p 0.009, 855 cases) and 3 days (rho −0.144, p 0.016, 278 cases). Over 5 days it comes before a higher one (rho +0.165, p 0.031, 171 cases; top tercile +4.08 %, t 1.98).
- **F5:** In rising calm, the next day after a Friday close beats the drift by +1.16 % (t 2.43, 87 days), and this held in every year from 2016 to 2021 (+0.47 % to +1.49 %). After a Monday close the next day trails it by −1.15 % (t −1.81, 86 days). This is the best of 7 weekdays and is on the long side, not the short side. The Friday effect also repeats the held "rising market late week gain" (045-01).
- **F6:** The other measures did not separate future 5-day returns in rising calm. For 20-day return, volume against its 20-day mean, range against its mean, close location, distance from the 20-day high and the volatility ratio, the high-minus-low tercile Welch t ranged from 0.12 to 1.73.

## Ideas
- No ideas: Across the forecast, ten bar measures, three horizons, weekdays, coins, windows and years, no short-side pattern in rising calm markets stood out from chance given the number of angles tried. The tested down-volume effect points the wrong way (F1, F2), the 3-day down-share lean does not hold over other horizons (F3), the scaled-return pattern flips sign (F4), and the only weekday pattern is long-side and already held (F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

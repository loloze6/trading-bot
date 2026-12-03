---
line: 7.g patterns
backtest: 033-01.d2.d3_agitated-decline-low-close-rebound_1d
idea tested: 033-01.d2.d3_agitated-decline-low-close-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6439 USD
---
## Findings
- **F1:** In falling agitated bars, the day's own fall predicts the next day better than the close's place in its range: on down days (158 cases on 70 days), the next-day excess return rises with the size of the fall scaled by the coin's 60-day swing, at -0.96 % per standard deviation of the scaled return (t -2.20, deviations summed per day), and steps up across the quartiles of the fall: +0.20 %, +0.68 %, +1.36 %, +2.36 %.
- **F2:** The close's place in the range adds nothing once the day's fall is known: on down days, a regression on both gives the scaled fall t -2.55 and the close's place +0.33 % per standard deviation, t +0.63; on all falling agitated bars, the close's place alone has slope -0.50 % per standard deviation (t -1.48, 375 cases, 150 days), and with the day's return beside it t -0.31. This fits the tested book's no effect (t +0.075).
- **F3:** The rebound after a large down day holds in every coin and every window large enough to read, so it is not one coin or one period. The rank correlation between the scaled fall and the next-day excess return is negative in all 5 coins (BCH -0.42, LTC -0.21, XMR -0.29, XRP -0.14, ZEC -0.10) and in all 3 windows with at least 10 cases (w13 -0.15, w14 -0.55, w17 -0.21).
- **F4:** A fall that also closes near the low (the scaled fall times one minus the close's place) grades the rebound (t +2.03, 158 cases, 70 days). Across its quartiles, the excess return is +0.34 %, +0.45 %, +1.15 %, +2.65 %, the total move is +0.69 %, +0.78 %, +1.50 %, +3.00 %, and the strength is 0.03, 0.08, 0.18, 0.42. In the top quartile the total move is about 9 times the 0.33 % cost of a trade.
- **F5:** The rebound fades within the day the brief names. On the 2-day grid, the slope on the scaled return is -0.04 % per standard deviation (t -0.08, 185 cases).
- **F6:** The large-fall rebound in F1 to F4 is close to books the map already holds in falling agitated, long (047-01.b1 scaled fall rebound, 041-03 drop against range rebound, 058-02.b1.g1.b2.b1 selloffs rebound). Its t near 2 also does not stand out from the many angles looked at: close place, range, returns over 1 to 20 days, drawdown, swing, volume, weekday and year. The weekday swings (Tuesday +2.1 %, t 2.60; Saturday -1.4 %, t -1.91) do not stand out either.

## Ideas
- `033-01.d2.d3.g1_deep-fall-low-close-rebound` (from F1, F2, F3, F4, F5, F6): In a falling, agitated market, a day that falls sharply against the coin's usual daily swing and closes near its low is followed by a rise over the next day, larger the deeper the fall measured against that swing and the nearer the close to the low.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

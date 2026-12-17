---
line: 7.g patterns
backtest: 133-03.b1.b3_calm-broken-tested-low_1d
idea tested: 133-03.b1.b3_calm-broken-tested-low
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4666 USD
---
## Findings
- **F1:** The tested idea's own cases show no effect, and the book cannot pay. The forecast<0 grid cases earn a mean excess short return of 0.375 % over 5 days (t 0.58, 225 case-days). The slope of that return on the forecast's size is −0.00026, so the stronger signal does not do better. The total move per case (+0.23 %) is only 0.7 times the 0.33 % cost of a trade. On the book's days in a position, its daily gain is −0.11 % in falling markets (256 days, t −0.47), −0.15 % in rising (61 days, t −0.46) and +0.16 % in choppy (87 days, t 0.50).
- **F2:** The brief's claim, that more touches give a stronger break, does not show in the bars. In calm markets, closing below the nearest 90-day swing low is followed by a 5-day excess fall of 1.6 % for 1 touch (t 1.81, 106 days), 3.1 % for 2 (t 2.74, 49 days), 3.5 % for 3 (t 1.77, 25 days) and 3.0 % for 4 or more (t 1.28, 23 days). The slope of the excess on the touch count is negative (−0.0035, t −0.52, 285 cases). Over all regimes, 5 or more touches give a smaller fall (1.3 %, t 0.77) than 3 touches (3.4 %, t 2.04).
- **F3:** The extra fall after a calm break below a low is mostly the falling-calm drift, which every short there collects. All falling-calm grid cases already run 1.4 % below the coin's normal 5-day drift (t −1.63, 281 cases, 136 days). Shorting calm declines is a box the map already fills: 8 falling-calm short strategies, including 070-01 "calm decline depth fade".
- **F4:** The mirror case, a close above a much-tested swing high, does not continue upward. Above a high touched 3 or more times, the 5-day long excess in falling-calm markets is −3.9 % (t −2.37, 16 cases). The short side after any break above a swing high in falling calm comes from the early windows: t 5.56 on 17 cases in w1–w9, against 1.4 % with t 1.00 on 57 cases in w10–w18. It is not stable.
- **F5:** The one graded pattern found repeats a book the map already holds. In rising-calm markets, a higher position in the 20-day range is followed by a higher 5-day excess return (beta 0.033 per standard deviation, t 2.14, 152 cases). The map already holds this in 058-02 "calm rising range position" and 107-01 "calm rise near recent high". Every other angle stays within noise, after about a hundred cells looked at:

## Ideas
- No ideas: The theme's effect is not in the data. Touch count does not grade the break (F2), and the mirror reverses instead of continuing (F4). The patterns that do reach t ≈ 2 are either the falling-calm drift or rising-calm range strength the map already holds (F3, F5), or unstable across windows (F4). None stands out from about a hundred angles tested (forecast, touches, depth, regimes, prior returns, volatility, weekday, windows).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

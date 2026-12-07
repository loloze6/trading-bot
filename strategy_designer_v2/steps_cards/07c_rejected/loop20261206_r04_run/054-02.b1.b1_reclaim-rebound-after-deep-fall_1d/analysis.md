---
line: 7.c no effect
backtest: 054-02.b1.b1_reclaim-rebound-after-deep-fall_1d
idea tested: 054-02.b1.b1_reclaim-rebound-after-deep-fall
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3928 USD
---
## Findings
- **F1:** The tested grading points the wrong way. On the falling agitated 5-day grid (62 cases with a 60-day return), the 5-day unusual move rises with the 60-day return (Spearman +0.33, p 0.0095). The deepest-fall tercile (mean 60-day return −52 %) gives −0.9 % (t −0.26, 11 days), against +3.1 % in the middle tercile (−34 %, t 1.72, 16 days) and +5.2 % in the shallowest (−13 %, t 2.10, 15 days). This matches the verdict's negative slope of −0.0055 on the forecast.
- **F2:** The reclaimed monthly low in falling agitated is rare but rebounds where it appears. In the explore half it occurs on only 4 of 140 reclaim cases (3 days). All 4 rose over 5 days, with an unusual move of +11.2 % (t 2.52), +5.7 % over 1 day and +16.1 % over 10 days. The verdict's 50 cases over all windows give +2.52 % (t 0.98, 32 days).
- **F3:** Outside falling agitated, the same reclaim tends to keep falling. Its unusual move across the other regimes is −2.1 % over 5 days (110 cases, 78 days, t −1.31) and −4.1 % over 10 days (t −1.87). It is −4.6 % over 5 days in rising calm (t −3.08) and −11.0 % over 10 days in choppy calm (t −3.58). The theme's rebound reading only holds inside the brief's regime.
- **F4:** Being in falling agitated at all already shows a small positive drift beyond the coin's normal one: +1.6 % over 5 days (103 grid cases, 49 days, t 1.12), present in all four coins (BTC +2.0 %, LTC +1.9 %, ZEC +2.0 %, XRP +0.4 %) and every year from 2018 to 2021. So part of a reclaim's 5-day gain there is the regime's own rebound rather than the signal.
- **F5:** In this regime, other features of the reclaim day show no reliable grading of the 5-day move. These are the distance of the close above the 30-day low (Spearman −0.11, p 0.32), the close's position in the day's range (+0.10, p 0.32), the lower wick (−0.04, p 0.65) and the 5-day return (+0.01, p 0.93).

## Ideas
- `054-02.b1.b1.c1_reclaim-rebound-after-shallow-fall` (from F1, F2, F4): In a falling, agitated market, when a coin's day trades below its lowest price of the past 30 days but closes back above that low, it rises over the next 5 days, and the rise is larger the shallower the coin's fall over the past 60 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

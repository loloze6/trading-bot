---
line: 7.c no effect
backtest: 054-01.b1.b1_weak-close-reclaim-rebounds_1d
idea tested: 054-01.b1.b1_weak-close-reclaim-rebounds
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3930 USD
---
## Findings
- **F1:** Over 10 days, a reclaimed 30-day-low pierce in a falling agitated market did +1.89 % better than an ordinary falling-agitated day, with Welch t 0.745 on 39 cases over 30 distinct days against 259 baseline days; the unusual move was +2.62 % per case (t 0.84 by day, strength 0.153 of a usual 16.90 % move), so the rebound points the brief's way but cannot be told from zero.
- **F2:** The grading the idea named went the other way: cases whose close sat nearer the day's low (the upper half of the forecast) earned 4.76 % less over 10 days than cases whose close sat nearer the day's high (upper minus lower −0.0476). This median split of 39 cases carries no t of its own, but it suggests the reclaims that closed firmly did the rebounding.
- **F3:** The book, sized up as the close neared the day's low, earned almost nothing on the days of its regime: Sharpe 0.041 against holding's about 0.55 (difference −0.510), lowest Sharpe with one window left out −0.257, yearly return −0.1 % over 2.51 years, and 0.71 bps a day on days in a position (15 % of the regime's days).
- **F4:** Cost is not what failed the book: the total move per case (+3.28 %) is 11.1 times the 0.29 % cost of a trade, and the unusual move 8.9 times; the weakness is the signal's grading and its uncertainty, not friction.
- **F5:** My two explorations of other horizons, of pierces that closed below the low, and of splits by close location, pierce depth, coin and window both failed to run (a binning error), so these findings rest only on the step 5 and step 6 record above.

## Ideas
- `054-01.b1.b1.c1_strong-close-reclaim-rebounds` (from F1, F2, F4): In a falling, agitated market, when a coin's day trades below its lowest price of the past 30 days but closes back above that low, it rises over the next 10 days, and the rise is larger the closer the day's close sits to the day's high.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 124-03_few-sessions-fall-rebound_1d
idea tested: 124-03_few-sessions-fall-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5247 USD
---
## Findings
- **F1:** Within falling agitated, the tested signal points the wrong way: on the 5-day regime grid (79 cases), the top third of the top-2 fall share is followed by a mean excess of -0.25 %, against +3.01 % for the bottom third (slope t -0.61, Spearman -0.16). The strategy's own forecast also slopes down: top third -1.69 %, bottom third +3.01 %, slope t -1.44.
- **F2:** The regime itself carries most of what the book earns. The 79 falling-agitated 5-day grid cases end +1.53 % above each coin's normal drift (t 1.37), and the 3-day grid cases end +0.88 % above it (130 cases, t 1.43). The signal adds nothing on top of this rise.
- **F3:** Over 114 trades, the mean net result is +2.76 % (t 3.71), and it grows with holding time: +1.11 % for the shortest third (about 1.7 days), +3.00 % for the middle third (5.2 days) and +4.17 % for the longest third (12.9 days). This follows the regime's drift accumulating over time, not a burst being repaid.
- **F4:** The book's 257 days with a position average +0.13 % (t 1.11). Its 10 best days add 1.74 times the whole sum and its 10 worst take away 1.35 times it, so the result rests on a handful of days.
- **F5:** I checked 11 features over 1-, 2-, 3-, 5- and 10-day horizons: 10-day return, 3-day return, 1-day return, 20-day swing, day range, close position in the day, top-2 share, relative volume, forecast and distance from the 60-day high. No slope or tertile gap reaches |t| 2. The largest are 20-day swing at 5 days (top third minus bottom third t -1.95, 69 cases), relative volume at 2 days (slope t 1.91) and day range at 2 days (slope t 1.79). With about 50 tests, these are what chance alone would produce.
- **F6:** The 5-day grid cases split by weekday (8 to 13 cases each), by year (3 to 31) and by coin (10 to 33) show no stable pattern. Coin means run from -0.75 % (ETH) to +2.95 % (ATOM), and weekday means swing between -5.7 % and +12.7 % on about 11 cases each, which is noise.

## Ideas
- No ideas: The burst-concentration signal points the wrong way and no slope across the angles checked (prior-day features, volume, close position, weekday, year, coin, horizons from 1 to 10 days, trade duration, the book's extreme days) stands out from chance; what the book earned is the falling-agitated regime's own rise, which the map already holds in five long rebound strategies.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

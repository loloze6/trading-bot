---
line: 7.g patterns
backtest: 133-06.b2.b1.b3.d3_agitated-crash-laggard-hold_1d
idea tested: 133-06.b2.b1.b3.d3_agitated-crash-laggard-hold
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4747 USD
---
## Findings
- **F1:** In agitated markets, on days when the 12 coins' average one-day log move was at or below -0.08, the coin's 3-day return beat its normal drift by +5.93 % (t 2.48, 45 cases, 20 days). The next two bins showed nothing: -0.08 to -0.05 gave +1.51 % (t 0.31) and -0.05 to -0.03 gave -1.63 % (t -0.87). So the rebound sits in a few extreme market-wide crash days, not in a graded response to the fall.
- **F2:** Across all agitated non-overlapping cases, the excess 3-day return does not grow with the market's one-day fall. The slope is 0.0087 (t 0.07, 764 cases, 340 days), and it is 0.001 (t 0.12) when the fall is scaled by the market's 20-day volatility. The steep grading the idea claims is not in the bars.
- **F3:** On agitated crash days (market move at or below -0.05), laggards returned +7.10 % in excess over 3 days (t 2.10, 38 cases, 28 days) and leaders +1.25 % (t 0.46, 53 cases). Among crash days at or below -0.03, the slope of excess return on the size of the lag was only 0.42 (t 1.04, 140 cases, 68 days). The lag adds little that the crash itself does not carry.
- **F4:** In calm markets the same crash-day laggards returned -0.38 % (t -0.25, 35 cases) and leaders -0.44 % (t -0.42). The agitated/calm split matters, but on samples too small to grade.
- **F5:** The coin's own lead or lag does not predict its next 3 days in any monotonic way.
- **F6:** Weekday, the coin's 20-day volatility quartile and rally days show no pattern beyond chance.
- **F7:** The book's daily return averaged +3.0 bps over 2172 window-days, and six windows (w1, w2, w3, w8, w9, w12) had no position at all.

## Ideas
- No ideas: Across about a hundred cells (market move, lead or lag over 1 and 3 days, agitation, trend, weekday, volatility, window), the only cells with |t| above 2 are either the tested crash rebound itself, concentrated in about 20 extreme agitated crash days with no grading (F1, F2), or non-monotonic middle quintiles (F5). None stands out from chance once that many angles are counted. The crash rebound in agitated falling markets is also already held on the regime map (for example 047-01.b1, 036-01.g1.b1, 058-02.b1.g1.b2.b1).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 133-03.g1.g4.g1_deep-night-fall-day-rebound_1h
idea tested: 133-03.g1.g4.g1_deep-night-fall-day-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6868 USD
---
## Findings
- **F1:** The tested night-fall rebound lives only in agitated markets. On one case per coin-day (the deepest fall at the 01:00 or 02:00 UTC close), the slope of the 24-hour excess return on the scaled 4-hour return is clearly negative there: choppy agitated -0.0161 (t -2.17, 241 cases), falling agitated -0.0088 (t -2.00, 218), rising agitated -0.0138 (t -2.47, 588). The calm regimes show nothing: choppy calm -0.0012 (t -0.36, 488), falling calm -0.0021 (t -1.01, 597), rising calm -0.0044 (t -0.76, 368).
- **F2:** In falling or agitated markets the night-fall rebound is graded and larger than a trade's cost. The slope is -0.0074 (t -2.72, 2146 cases), with a mean excess 24-hour return of +0.58 % (t 2.55 by day). The excess rises from +0.006 % in the shallowest fall quintile (scaled -0.14) to +1.44 % in the deepest (scaled -2.79), and falls under -1.5 usual moves give +1.39 % (t 2.16, 504 cases). The deepest cases therefore earn about 4.5 times the 0.31 % cost, where the whole idea earned 0.8 times it.
- **F3:** In the same falling or agitated markets the rebound peaks at 24 hours and fades after. The excess return is +0.40 % at 6 hours (t 3.59), +0.42 % at 12 hours (t 2.49), +0.58 % at 24 hours (t 2.55) and +0.18 % at 48 hours (t 0.61). The slope t is -1.50, -1.87, -2.72 and -1.88 at those horizons.
- **F4:** The brief's contrast between quiet and busy hours does not hold. Falls closing in busy hours (14:00 to 17:00 UTC) in the same falling or agitated markets rebound as much: slope -0.0047 (t -2.78, 2830 cases, 1090 days), mean excess 24-hour return +0.70 % (t 3.65). Across all regimes and hours, the slope of the 24-hour return on the 4-hour return is negative at closes 00:00 to 02:00 (t -1.67, -2.86, -1.58) but positive at closes 05:00 to 08:00 (t +1.33 to +1.63).
- **F5:** The hour ending 22:00 UTC is the one hour that stands out among the 24.
- **F6:** The 22:00 UTC hour's rise is graded by the fall before it. Its slope on the coin's scaled 4-hour return up to the 21:00 close is -0.00094 (t -2.90, 8268 cases). By quintile of the prior 24-hour return it goes from +0.216 % (scaled -1.69) to +0.017 % (scaled +2.07). Even the best quintile stays under the 0.31 % cost, and from the 21:00 close the next 4 hours add only +0.175 % (t 3.41).

## Ideas
- `133-03.g1.g4.g1.g1_agitated-deep-night-fall-rebound` (from F1, F2, F3): In an agitated market, a coin's fall over the four hours ending one to two hours after the UTC day turn is followed by a rise over the next 24 hours, larger the larger that fall is compared with the coin's usual four-hour move.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `133-03.g1.g4.g1.g2_late-evening-hour-fall-rebound` (from F5, F6): A coin rises over the hour ending 22:00 UTC, more the more it has fallen over the four hours before that hour, measured against its usual four-hour move.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

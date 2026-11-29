---
line: 7.g patterns
backtest: 092-01_falling-market-spike-day-two-rise_1d
idea tested: 092-01_falling-market-spike-day-two-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4220 USD
---
## Findings
- **F1:** The tested day-two continuation is not reliably there; in a falling market (60-day return below -10 %) the day-two excess return after rises of 2 to 3 usual moves is +2.04 % (t 1.49, 43 cases), and after rises above 3 moves it is +6.56 % (t 2.86), but only 11 cases carry that, so the larger effect rests on too few cases to stand apart from chance.
- **F2:** Measured the workflow's way (agitation as a percentile of the past year), big rises in a falling market give day-two excess of +2.48 % (t 1.39, 18 cases, 13 days) when calm and +5.34 % (t 1.10, 11 cases) when agitated. No single falling profile holds the effect. In the calm case it comes from w1 to w12 (+3.66 %, 13 cases) and turns negative in w13 to w18 (-0.59 %, 5 cases), driven mostly by BCH (5 cases, +5.89 %).
- **F3:** The grading of day-two return by the size of the rise is weak everywhere. The correlation between the scaled rise and the scaled day-two excess is 0.116 over 906 up days in a falling market, 0.058 over 362 up days in a calm falling market, and 0.065 over 3,634 up days overall.
- **F4:** Over three days, rises of 2 or more usual moves in any trend show a size gradient. The excess is +0.68 % for 2 to 2.5 moves (t 0.53, 133 cases), +4.06 % for 2.5 to 3 (t 1.40, 70), +10.10 % for 3 to 4 (t 1.79, 56) and +4.28 % above 4 (t 0.73, 12). It peaks in rising calm markets at +17.7 % (t 1.83, 33 cases), a profile the map already fills with 9 long continuation strategies.
- **F5:** Large falls that close in the bottom fifth of their range rebound over three days by +3.59 % (t 2.03, 95 cases), and falls beyond 3 usual moves rebound by +6.61 % (t 2.04, 27 cases). This repeats the "wide low close rebound" and "scaled fall rebound" ideas the map already holds in the agitated and falling agitated long cells.
- **F6:** Weekday next-day excess returns range from -0.38 % on Monday (t -1.09) to +0.46 % on Friday (t 1.64). Across volatility quartiles, the next-day excess stays between -0.11 % and +0.19 % with |t| below 0.7. Neither angle shows a pattern.

## Ideas
- No ideas: Across about 20 angles (trend, agitation, rise and fall size, close position, weekday, volatility, window half, coin), no pattern reaches a t that stands out from multiple testing; the only ones near t 2 rest on 11 to 27 cases or repeat rebound and rising-calm continuation ideas the profile map already holds.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

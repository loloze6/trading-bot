---
line: 7.e profitable but not proven
backtest: 127-01.e1.e1_stretched-heavy-volume-next-day_1d
idea tested: 127-01.e1.e1_stretched-heavy-volume-next-day
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4567 USD
---
## Findings
- **F1:** The book's summed contributions are 7.08, and the coins' normal drift explains only 2.22 of that (31 %); the other 4.87 is timing. So the book does not live off the market's own rise.
- **F2:** The gain is concentrated. Window w16 brings 3.76 of the 7.08 (53 %), the top 20 coin-days bring 62 % and the top 50 bring 108 %. DOGE adds 1.51 from only 62 coin-days, and w18 loses 0.73.
- **F3:** The idea's grading by stretch is not in the data. On rising heavy-volume days that close above the 20-day mean, the 1-day excess move by stretch quintile is +1.29 %, +0.39 %, +1.11 %, +0.59 %, +1.75 %. The lowest-stretch quintile is significant alone (t 2.26, 181 cases), which matches the verdict's slope t of 0.97.
- **F4:** The book earns from a combination: heavy volume and a close above the 20-day mean. On rising days that combination is followed by +1.03 % excess over 1 day (t 3.46, 901 cases) and +4.03 % over 3 days (t 3.22, 298 cases). Heavy volume below the mean gives -0.17 % over 1 day. Light volume gives +0.13 % above the mean and -0.32 % below it.
- **F5:** Among rising days that close above the 20-day mean, the effect grows with volume. Over 1 day, the volume-ratio quintiles give -0.01 %, +0.38 %, +0.37 %, +0.80 %, +1.08 % (top quintile t 1.90 by day). Over 3 days they give -1.01 %, -0.15 %, +1.40 %, +4.61 % (t 3.03), +3.48 %, with a slope of +3.0 % per unit of log volume ratio.
- **F6:** Below the 20-day mean, volume does not help. On rising days closing under the mean, the 3-day excess by volume tercile is -0.51 %, -0.99 %, -1.14 %, all with |t| < 1.2.
- **F7:** The 3-day effect of heavy volume above the mean survives the concentration in F2:
- **F8:** The effect does not depend on the day closing up. On heavy-volume above-mean days, the 3-day excess is +4.63 % after an up day (t 2.09) and +2.94 % after a down day (t 1.85).
- **F9:** The effect is not specific to one agitation state. The 1-day excess on heavy-volume above-mean days is +1.04 % in agitated (t 2.18, 380 cases), +0.73 % in calm (t 1.69, 234 cases) and +1.26 % with agitation unknown (t 2.13).

## Ideas
- `127-01.e1.e1.e1_rising-above-mean-volume-continuation` (from F3, F4, F5, F6, F7, F8): In a rising market, on a day that closes above its 20-day mean, the heavier the day's volume against the coin's 30-day average volume, the larger the coin's rise over the next three days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

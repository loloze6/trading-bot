---
line: 7.e profitable but not proven
backtest: 126-02_calm-uptrend-repeated-heavy-up-days_1d
idea tested: 126-02_calm-uptrend-repeated-heavy-up-days
step 5: mismatch
step 6: profitable enough
mode: one call
explorations: 3
cost: 0.5962 USD
---
## Findings
- **F1:** The book is almost always long in rising calm, so its gain is mostly the market's own rise. The forecast never falls below 5 in the regime (median 5, minimum 5), 90.5 % of regime bars hold a position (mean allocation 0.26), and of the 13.06 bps mean daily position return, 8.11 bps is the coin's mean drift times the position, leaving 4.95 bps of timing.
- **F2:** One coin and a few days carry the gain. ETH makes 90.9 % of the summed position returns and the top 10 coin-days make 59.5 %; 2017 alone makes 53 %. Without ETH the book earns 1.97 bps a day against 3.63 bps of drift, so its timing there is negative (n = 658 coin-days).
- **F3:** The tested idea's effect is not separable from noise. On the 5-day grid in rising calm, the excess return averages +0.65 % with t = 0.65 (n = 211). The slope of excess return on the forecast has t = 2.01, but the slope on the raw 5-day up-volume sum has t = 1.36 (n = 156), and step 5 found only 28 % of active bars in the plan's situation.
- **F4:** The rising calm regime pays early and gives back late. The next-day return by days since the regime started is +40 bps (0–10 days, n = 376), +103 bps (10–30, n = 333), −7 bps (30–60, n = 267) and −63 bps (over 60, n = 117). On the 5-day grid, the slope of excess return on the regime's age is negative with t = −2.42 (n = 211).
- **F5:** In rising calm, the larger the day's own return, the larger the coin's excess return over the next 5 days: slope 0.52, t = 2.70, n = 201 grid cases.
- **F6:** The brief's single heavy-volume up day shows a graded tilt but no proof. On grid up days in rising calm, the slope of 5-day excess return on log volume ratio has t = 1.55 (n = 79). The top volume quartile averages +7.9 % (median +1.1 %, t = 1.40, n = 20, 11 of them ETH) against −0.07 % for the rest. On all overlapping up days, the volume-ratio quintiles run from −2.7 % (lowest) to +5.7 % (highest).
- **F7:** In rising agitated markets, the same volume grading shows nothing (slope t = −0.65, n = 117), as the brief expects. The past 60-day return grades the 5-day excess return in rising calm, from −3.6 % to +3.9 % by quartile (t = 1.66), but the map already holds this as calm rise stretch continuation.

## Ideas
- `126-02.e3_single-heavy-up-day-continues` (from F6, F7, F3): In a rising, calm market, the heavier a single up day's volume against the coin's own 30-day average volume, the larger the coin's rise over the next 5 days.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `126-02.e1_young-calm-rise-continues` (from F1, F2, F4): In a rising, calm market, the fewer days since the coin's close settled above its 200-day mean with calm swings, the larger the coin's rise over the next 5 days. A fresh calm uptrend pays most and an old one least.
- `126-02.e2_calm-uptrend-strong-day-continues` (from F5, F3): In a rising, calm market, the larger a coin's one-day return, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

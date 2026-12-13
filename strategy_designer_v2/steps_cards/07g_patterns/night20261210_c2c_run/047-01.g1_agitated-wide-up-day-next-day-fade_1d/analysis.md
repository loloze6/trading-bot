---
line: 7.g patterns
backtest: 047-01.g1_agitated-wide-up-day-next-day-fade_1d
idea tested: 047-01.g1_agitated-wide-up-day-next-day-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3925 USD
---
## Findings
- **F1:** In falling agitated bars, the drift-adjusted next-day return is positive rather than negative: +0.43 % per coin-day (t 1.41, 363 cases on 180 days). Over 2 days it is +0.85 % (t 1.30, 180 cases) and over 5 days +2.25 % (t 1.31, 72 cases), so nothing in this regime points to a fall that a short could capture.
- **F2:** Up days in the regime are not followed by a fall. Their drift-adjusted next-day return is +0.20 % (t 0.65, 205 cases on 116 days), +0.53 % over 2 days (t 0.73) and +3.95 % over 5 days (t 2.30, 38 cases on 20 days), against the brief's claimed fade.
- **F3:** The size of an up day grades the next move the wrong way for a short. On up days the Spearman correlation with the next-day drift-adjusted return is +0.08 for the day's return and +0.095 for the 10-day return. The top tercile of the day's return earns +0.64 % (t 1.32) against -0.20 % (t -0.41) for the bottom tercile, so larger rises are followed by slightly larger further rises.
- **F4:** The tested grading, the day's range against its 20-day mean, carries no short-side information. Its correlation with the next-day return is -0.035 on up days and -0.038 on all regime days. Both its top and bottom quintiles are followed by gains: +1.34 % (t 2.33) and +1.39 % (t 1.66), 67 cases each.
- **F5:** The other angles looked at on regime days also showed no negative next-day or 3-day return with |t| above 2 in any quintile or tercile. These were close location, candle body, upper wick, volume against its 20-day mean, distance to the 20-day high, low and mean, 20-day volatility, and the 3-, 5- and 20-day returns. The few |t| above 2 are all positive, among roughly 60 cells tested.
- **F6:** The book's active bars earned little drift-adjusted next-day return on any coin: BTC +0.02 % (87 bars), ZEC -0.13 % (40), XMR +0.43 % (41) and ATOM +1.11 % (29). No coin holds a short-side edge for the strategy to concentrate on. The weekday splits (Tuesday +1.46 %, t 2.51, one of 7) and the years (2019 -0.22 % on 93 cases is the only negative year) are not distinguishable from chance given the number of angles tested.

## Ideas
- No ideas: Across the forecast, the day's return, range, close location, wick, volume, trend distances, volatility, weekday, year and coin, no pattern in falling agitated bars points to a fall after the situation (every return with |t| above 2 is positive, F1–F5), so there is no short-side idea in this regime that the data supports.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

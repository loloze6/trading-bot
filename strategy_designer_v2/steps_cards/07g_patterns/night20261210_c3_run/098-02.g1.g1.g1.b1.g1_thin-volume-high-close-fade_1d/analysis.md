---
line: 7.g patterns
backtest: 098-02.g1.g1.g1.b1.g1_thin-volume-high-close-fade_1d
idea tested: 098-02.g1.g1.g1.b1.g1_thin-volume-high-close-fade
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4644 USD
---
## Findings
- **F1:** The book loses because of how long it holds, not because the signal is wrong. Of its 489 trades, the 209 that lasted 2 days earned +0.48 % gross (+0.38 % net). The 118 that lasted 1 day lost -1.74 % gross. The 52 that lasted 3 days lost -1.29 %. The 36 that lasted 6 to 8 days lost -3.6 % to -4.1 %. The mean trade was -0.66 % gross and -0.76 % net, so the 2-day give-back the verdict measured (+0.75 % unusual move) is lost on the other holding lengths.
- **F2:** On the 2-day grid of rising calm days (721 cases), the short's gain rises with the day's close location. The slope is +0.76 % per standard deviation (day-clustered t 2.10, Spearman 0.12). It points the same way in all three window thirds (+1.12 %, +0.92 %, +0.71 %). By quintile, the close location's top two quintiles (0.68 to 1.0) gave +1.68 % (t 2.82) and +0.96 % against -0.52 % to -1.10 % in the lower three.
- **F3:** Close location and volume thinness together sort the next two days better than either alone. The score close location minus log volume ratio has a slope of +0.91 % per standard deviation (day-clustered t 2.78, 597 cases). Its top quintile gave +1.13 % short excess (t 1.79), and the short excess was also positive after 1 day (+0.60 %). Its two lowest quintiles gave -0.99 % and -1.75 % (t -2.44), so part of the gradient again comes from the low end, as the brief warned.
- **F4:** A small upper wick goes with the give-back. The short gain falls as the upper wick grows: slope +0.74 % per standard deviation of the negative wick, day-clustered t 2.39. The wick's lowest-but-one quintile gave +1.32 % (t 2.29) and its top quintile (wick above 0.39 of the range) gave -1.65 % (t -2.43).
- **F5:** In rising calm days, the opposite situation continues upward rather than giving back. The top quintile of the 10-day return scaled by swing gave -1.95 % short excess (t -2.22). The top quintile of the volume ratio (above 1.55 times the 20-day mean) gave -1.42 % (t -2.21). A strong run or a heavy-volume day is not a fade.
- **F6:** Weekday, year, distance to the 20-day high and the day's range against its swing showed no effect that stands out after this many angles. All weekday t are under 1.9 in absolute value, and the strongest other quintile t is -2.2, the same size as noise at this count.

## Ideas
- `098-02.g1.g1.g1.b1.g1.g1_thin-top-close-two-day-fade` (from F1, F2, F3, F4): In a rising, calm market, a day that closes at the very top of its range, with little upper wick, on volume light against the coin's average volume of the past 20 days is followed by a fall over the next two days. The fall is larger the nearer the close sits to the high and the lighter the volume, the two together.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

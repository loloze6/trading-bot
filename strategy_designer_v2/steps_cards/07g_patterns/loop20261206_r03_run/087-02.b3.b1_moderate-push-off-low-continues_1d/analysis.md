---
line: 7.g patterns
backtest: 087-02.b3.b1_moderate-push-off-low-continues_1d
idea tested: 087-02.b3.b1_moderate-push-off-low-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5805 USD
---
## Findings
- **F1:** Inside rising agitated markets, the tested push off the 3-day low does not predict the next 3 days once the cases of one day are taken together: the slope of the excess 3-day return on the push is +0.0028 per swing unit with t 0.44 (448 grid cases on 257 days). At 5 days it is t 0.68 (266 cases, 153 days). The 5-day low version is t 0.21 at 3 days and t 0.62 at 5 days.
- **F2:** The rising agitated regime itself adds nothing over holding the coin: the mean excess 3-day return there is +0.22 % with t 0.49 (603 grid cases). The other regimes range from t −1.82 (rising unknown) to t +1.66 (rising calm), and none passes 2.
- **F3:** The one band of the push that looks strong is a single cell among many cut. The band from 0.87 to 1.73 swings gives +2.47 % excess over 3 days, with a naive t of 2.79 on 82 cases. Its neighbours do not support a graded effect: the band from 0 to 0.87 gives −0.09 % (175 cases), from 1.73 to 2.6 gives +1.37 % (t 0.65), and above 2.6 gives −0.42 %. The quintile Spearman correlation is 0.07 (p 0.13).
- **F4:** Closes nearest their 20-day high are followed by +3.20 % excess over 3 days in the top quintile (t 2.54, 90 cases). This does not hold together across coins or years:
- **F5:** The weekday pattern does not survive the number of angles read: Tuesday gives +3.42 % with t 2.29 and Thursday gives −1.76 % with t −2.39, among 7 weekdays and on about 85 cases each.
- **F6:** The book's profit rests on a few days: the 10 % of days with the largest absolute moves carry 82 % of its summed daily return (932 days in a position, mean 12.6 bps a day). The trades gain 3.83 % net on average (t 7.65, 825 trades, 60 % winners), but these are summed trade returns and overlap the coin's drift. They are not a measure of timing.

## Ideas
- No ideas: Across the push, return, distance-to-high, volatility, volume, range, weekday and regime angles in rising agitated markets, no pattern stood apart from chance once the cases of one day were counted together (best day-clustered slope t 0.68). The one strong-looking cell, nearness to the 20-day high, flips sign across coins and years, and the map already holds it (034-01).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

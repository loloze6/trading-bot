---
line: 7.g patterns
backtest: 132-02.g1.g1_close-at-high-next-day-fade_1d
idea tested: 132-02.g1.g1_close-at-high-next-day-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3880 USD
---
## Findings
- **F1:** In choppy agitated coin-days, the clearest short-side pattern is the tested idea itself: the top third of close location against the bottom third gives a next-day excess return of -0.47 % against +0.65 %, Welch t -2.08 (200 cases each on the 1-day grid), and the 3-day (t -0.67) and 5-day (t -1.31) horizons do not carry it.
- **F2:** The one-day move scaled by the coin's 20-day swing gives a next-day difference of top third minus bottom third of t -2.00 (192 against 191 cases), but almost all of it is the bottom third rebounding (+1.29 %, t 2.81), which is a long-side effect outside this research's short side; the top third earns -0.09 % (t -0.17).
- **F3:** Volume, the brief's marker of covering, does not grade the fade of up days. On 309 up days the next-day correlation of log volume ratio with the scaled forward return is rho -0.0007, and the next-day volume terciles rise from -0.65 % to +0.08 % (top minus bottom t +0.92); only the 3-day horizon leans the brief's way (slope t -1.55, terciles top minus bottom t -1.71, 107 cases), which is under 2.
- **F4:** Strong up days split by volume do not fade more on heavy volume in a stable way. Over 3 days heavy volume ends lower on BTC (-2.4 % against +1.5 %, 10 and 17 cases) and ZEC (-2.4 % against +0.7 %, 27 and 25 cases), but not on LTC (+1.8 % against +1.6 %, 25 and 19 cases); by window, the sign flips with only 1 to 31 cases per cell.
- **F5:** The book's worst and best days come from the same kind of bar. The worst decile of daily P&L (-5.14 %) follows up days with a high close (z1 0.40, close location 0.72), and so does the best decile (+3.56 %, z1 0.87, close location 0.79, volume ratio 1.44); its losses are rallies that keep going, not a separate situation that could be avoided.
- **F6:** Neither weekday nor window separates next-day returns: weekday means run from -1.23 % to +2.39 % on 83 to 89 days each, and window means run from -1.33 % to +1.62 % with no consistent sign. The 3-day and 10-day stretch, the day's range and volume alone give no tercile difference beyond |t| 1.07 at any horizon.

## Ideas
- No ideas: Across the forecast, the one-day, 3-day and 10-day moves, volume, the day's range, close location, weekday, window and the book's largest gains and losses (about 40 comparisons on 603 choppy agitated coin-days), the only short-side pattern at |t| about 2 is the tested close-at-high fade itself (t -2.08, size 0.02 of a usual move, under the 0.31 % cost), and nothing else stands out from chance after that many looks.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

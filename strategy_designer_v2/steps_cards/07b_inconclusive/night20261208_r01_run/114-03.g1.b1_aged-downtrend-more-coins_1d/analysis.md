---
line: 7.b inconclusive
backtest: 114-03.g1.b1_aged-downtrend-more-coins_1d
idea tested: 114-03.g1.b1_aged-downtrend-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2284 USD
---
## Findings
- **F1:** Step 5's main measure lies on the idea's side but is short of the bar: the slope t is +1.54 on 861 falling-regime grid cases (confirm needs 2), and the oldest third of falls ends -1.94 % below the youngest third. The idea's size cannot be told from zero: an unusual move of -0.70 % per case, t -0.68 over 281 days, a strength of -0.038 of a usual move of 14.50 %.
- **F2:** On the explore half, the 10-day excess return falls with the fall's age by only -0.49 % per 100 days, t -0.36 on 145 independent cases. The 5-day horizon gives t -0.57 on 295 cases and the 20-day horizon gives t -0.27 on 70 cases, so no horizon shows the effect clearly.
- **F3:** The effect does not grow with age; it flips sign from one age bucket to the next. Mean 10-day excess returns by age are +0.7 % (0–40 days, n 40), +2.6 % (40–60, n 21), +0.1 % (60–90, n 20), -3.5 % (90–120, n 14), +5.2 % (120–180, n 19), -7.4 % (180–250, n 14) and +1.9 % (250–400, n 17), with no bucket's t beyond ±1.6.
- **F4:** The effect is not held in one part of the data; it changes sign across periods and coins.
- **F5:** The brief's second claim, that rebounds early in a fall are given back, is not in the data. Young falls (under 60 days) whose past 20 days rose went on to a +4.9 % 10-day excess return (t 1.66, n 17), against -1.0 % for older falls after a rise (n 27).
- **F6:** No more data is available for this test. It already used all four folds and every coin with history in them; the only other coins, SUI, TAO and ONDO, are in fold D only and are too young to reach the falling regime's 220 days of history in useful numbers.
- **F7:** The idea's move would cover a trade's cost, but it is not reliable, and the book lost money. The total move is -1.40 % per case, 4.6 times the 0.30 % cost, yet the unusual part has t -0.68. The book's Sharpe is -0.119, its yearly return -16.5 % and its Calmar -0.185.
- **F8:** The one clear 10-day effect in these records is off the theme. It is in the choppy regime, not the falling one: a mean excess return of -3.6 %, t -3.39 on 137 cases, against +0.4 %, t 0.33 on 145 falling cases.

## Ideas
- No ideas: The theme's effect is not in the data. The tested idea is short of the bar with no more data available (F1, F6), and its effect neither grows with the fall's age nor holds in any coin, year, regime or horizon (F2–F5); the only clear effect is in the choppy regime, off this brief's falling-market situation (F8).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

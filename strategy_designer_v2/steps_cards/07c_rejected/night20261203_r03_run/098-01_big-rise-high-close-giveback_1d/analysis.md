---
line: 7.c no effect
backtest: 098-01_big-rise-high-close-giveback_1d
idea tested: 098-01_big-rise-high-close-giveback
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4058 USD
---
## Findings
- **F1:** In rising calm markets the next days run against a day's own move across the whole range, not only after strong closes. The rank correlation of the day's return, scaled by its 30-day swing, with the next 2 days' return minus drift is −0.12 (p 0.016, 396 grid cases). It is −0.11 over 1 day (p 0.002, 800 cases) and −0.16 over 3 days (p 0.010, 260 cases). Over 5 days it turns +0.08 (p 0.34, 155 cases), so the effect is gone within a week.
- **F2:** Where the day closes in its range grades the next 2 to 3 days more strongly than the size of the rise. The rank correlation of the close's place in the day's range with the excess return is −0.16 over 2 days (p 0.001, 396 cases) and −0.16 over 3 days (p 0.011, 260 cases), against −0.12 and −0.16 for the scaled rise.
- **F3:** Much of the gradient comes from the falling end, which is the end the short-only test never trades. After days falling more than 1 usual move, the next day gains +0.91 % beyond drift (t 2.41, 90 cases) and the next 2 days +1.83 % (t 1.89, 51 cases). After a rise of 0 to 0.5 usual moves, the next 2 days still gain +0.83 % (t 1.52, 88 cases).
- **F4:** The biggest days, the ones the test's multiplied forecast weights most, do not give back over 2 days.
- **F5:** The give-back does exist at the high-close end, but on moderate rises. Days rising 0.5 to 1.5 usual moves that close in the top third of the range fall −1.22 % beyond drift over 2 days (t −2.16, 80 cases) and −2.00 % over 3 days (t −2.32, 47 cases). Their total move is −0.76 % over 2 days and −1.34 % over 3 days, which is 2.5 to 4.5 times the 0.30 % cost of a trade. Over 5 days they turn to +1.15 % (t 0.73, 24 cases).
- **F6:** Inside up days, the product of rise and close place does rank the 2-day excess return (rho −0.15, p 0.022, 221 cases). But this is not uniform across years or coins:
- **F7:** In the backtest itself, the test's forecast shows no edge and the book loses. The forecast standardised the product and weighted the largest stretches most, which F4 shows do not reverse. Its short gain had a t of +0.06 on 425 days. Its unusual move was +0.24 % against a normal drift of −0.28 % in the short's direction, so the total was −0.04 %, against a 0.30 % cost. The book's Sharpe was −1.42.

## Ideas
- `098-01.c1_calm-uptrend-high-close-fade` (from F2, F1, F5): In a rising, calm market, the nearer a day closes to its high, the larger the coin's fall against its normal drift over the next three days.
- `098-01.c2_moderate-rise-strong-close-giveback` (from F5, F4, F2): In a rising, calm market, a day that rises against the coin's usual daily move over the past 30 days and closes near its high is followed by a fall over the next three days. The fall is larger the nearer the close sits to the high, while the rise stays within one and a half usual daily moves.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

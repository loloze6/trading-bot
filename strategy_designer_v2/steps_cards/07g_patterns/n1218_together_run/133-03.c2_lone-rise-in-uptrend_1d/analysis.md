---
line: 7.g patterns
backtest: 133-03.c2_lone-rise-in-uptrend_1d
idea tested: 133-03.c2_lone-rise-in-uptrend
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4057 USD
---
## Findings
- **F1:** After a 3-day move, the coin's unusual move over the next 3 days in the direction of its own move showed no contrast by how many coins moved with it. Broad falls gave +1.03 % (t 1.40, 686 cases, 204 days) and broad rises +0.59 % (t 0.70, 635 cases, 186 days). Lone falls gave +0.33 % (t 0.31, 114 cases) and lone rises -0.29 % (t -0.22, 129 cases). Broad moves did not revert and lone moves did not carry on.
- **F2:** Over the next 10 days the sign ran against the brief but was still noise: lone moves were -3.2 % for falls and -2.9 % for rises (t -0.64 and -0.59, 33 and 32 cases), broad moves +1.9 % and +2.1 % (t 0.65 and 0.65).
- **F3:** The tested situation itself, lone moves in a rising market, gave -4.7 % over 10 days (t -0.83, 36 cases, 33 days). In the same market broad moves gave +4.4 % (t 0.93, 126 cases). Neither can be told from 0.
- **F4:** The market's mean 3-day move, cut into fifths, gave next-3-day unusual moves from -0.83 % in the lowest fifth to +1.11 % in the highest. The t stayed within ±1.17 (about 130 to 175 days per fifth), so the slope is not a measurable continuation of the market's move.
- **F5:** The weekday pattern is not reliable. On raw daily returns it looked strong: +0.76 % on Saturday (t 3.87) and +0.59 % on Friday (t 2.67). After removing the drift and taking each day's cases together it fades: Friday +0.39 % (t 1.34), Saturday -0.11 % (t -0.41). Friday and Saturday split by half of the windows gave t 0.48 and 0.58.
- **F6:** The coin's 3-day move relative to the other coins did not predict its relative return over the next 3 or 10 days in a straight line. The largest t was -1.78 in the fourth fifth at 3 days, against +0.39 in the top fifth.
- **F7:** Other cuts showed no t above 1.72:
- **F8:** On the book's best 5 % of days the coin had already risen +29.9 % over the prior 3 days. On its worst 5 % it had fallen -9.0%. The book's extreme days come from riding the coin's own large swings, not from the breadth contrast.

## Ideas
- No ideas: Over more than 60 groupings checked across breadth, direction, regime, agitation, volatility, weekday, relative strength and the book's extreme days, no pattern reached a day-clustered t of 2. The best were +1.65 and -1.78, which is about what chance gives across that many cuts, so no finding can support a new idea.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

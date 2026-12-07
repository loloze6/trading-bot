---
line: 7.g patterns
backtest: 042-01.d2.b1_graded-fall-low-close-rebound_1d
idea tested: 042-01.d2.b1_graded-fall-low-close-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4561 USD
---
## Findings
- **F1:** In falling agitated markets the largest one-day falls (the lowest fifth of the day's return in 20-day standard deviations, mean −1.04 sd) were followed by a next-day excess return of +1.26 % (t 1.92, 93 cases on 51 days), against −0.13 % to +0.24 % for the top three fifths. Over a 2-day non-overlapping grid the same cases gained +3.24 % excess (t 2.42, 40 cases on 22 days), and over 3 days +3.66 % (t 1.79, 31 cases on 20 days). That 2-day move is about 11 times the 0.29 % cost of a trade, against 1.5 times for the tested book's average case.
- **F2:** Among falling agitated down days, the next-day excess return grows with the depth of the fall, though not cleanly. By quartile of the fall it was +0.57 % (t 0.95; mean −0.11 sd), +0.93 % (t 0.95; −0.33 sd), +1.38 % (t 1.95; −0.71 sd) and +1.22 % (t 1.53; −1.34 sd). The shallow falls, which the tested forecast also enters, carry under half the move of the deep ones, and this dilutes the book's per-case size.
- **F3:** The big-fall rebound is positive on all four coins in falling agitated markets: BTC +0.61 %, LTC +1.18 %, XRP +1.70 % (t 2.19) and ZEC +2.22 %. It is positive in 4 of the 5 windows with cases (w10 at 0.00 %). The same fall cut gives only +0.14 % in falling calm (t 0.39, 384 cases) and −0.58 % in rising calm, so the effect lives in agitated markets. Choppy agitated shows +1.53 % (t 2.07), a cell the map already holds with the 077 family.
- **F4:** The close's place in the range adds little on its own in falling agitated markets. Its day-clustered slope is −0.40 % per sd (t −1.60, 522 bars), and the lowest two fifths of close location gain +0.69 % and +0.78 % against −0.28 % and −0.23 % for the top two. Inside the second-deepest fifth of falls, a close in the lower half gained +1.14 % (59 cases) against +0.12 % for the upper half (35 cases).
- **F5:** A down day on an unusually narrow range in a falling agitated market was followed by +2.85 % excess the next day (t 2.32, 38 cases on 25 days). The narrowest fifth of ranges overall (range 0.67 of the 20-day sd) gained +1.61 % (t 2.10, 94 cases on 55 days), positive on all four coins (BTC +2.41 %, t 2.68). The same narrow cut gives −0.20 % in falling calm and −0.81 % in falling unknown. This pattern is not graded beyond the narrowest fifth (the next fifth is −0.39 %), it is near 0 in w14 and w17, and with this many angles examined it is only borderline.
- **F6:** The tested book's 161 trades held a median of 1 day, won 60 % of the time and averaged +0.91 % net. Falling agitated bars where the book held a position gained +0.81 % excess next day, against −0.02 % on its 349 flat bars. Its days in a position therefore pick up real rebounds, but too thinly sized and too diluted by shallow falls to beat holding.

## Ideas
- `042-01.d2.b1.g1_deep-fall-two-day-rebound` (from F1, F2, F3, F6): In a falling, agitated market, the larger a day's fall measured in the coin's usual daily moves, the larger the coin's rise over the next two days.
- `042-01.d2.b1.g2_fall-depth-low-close-rebound` (from F1, F2, F4): In a falling, agitated market, the deeper a down day's fall in usual daily moves combined with a close lower in its high-low range, the larger the coin's rise over the next day.

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `042-01.d2.b1.g3_narrow-down-day-rebound` (from F5): In a falling, agitated market, the narrower a down day's high-low range compared with the coin's usual daily move, the larger the coin's rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 133-01.c1.g1_far-close-above-high-continues_4h
idea tested: 133-01.c1.g1_far-close-above-high-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6333 USD
---
## Findings
- **F1:** The tested continuation after a 4h close above the prior 24h high does not hold beyond its first 12 hours. Over 3 bars it earns an unusual +0.33 % (t 1.85, 2595 cases on 1047 days). Over 6 bars this turns to −0.29 % (t −0.93, 1169 cases). The verdict's own size is +0.08 % unusual and +0.17 % total per case, against a trade cost of 0.31 %, so no change of holding or sizing can make this book pay.
- **F2:** The brief's sweep-and-reclaim, taken on all bars, shows no lean back into the range. A pierce of the 24h high that closes back inside, faded short, gives +0.10 % over 12h (t 0.79, 2463 cases) and +0.36 % over 24h (t 1.48, 1296 cases). A pierce of the 24h low that closes back inside, bought long, gives −0.04 % over 12h (t −0.29) and +0.02 % over 24h (t 0.06, 979 cases).
- **F3:** The only cell with a t above 2.5 is the high-side sweep faded short in a calm market over 24h. It gives +0.85 % (t 2.82, 433 cases on 294 days), against +0.27 % for other calm bars shorted. The difference is +0.58 % with Welch t 2.38. Over 12h it gives only +0.07 % (t 0.44), and over 36h +0.73 % (t 0.73 against other calm bars).
- **F4:** That calm high-side fade is not graded the way the brief says, and it partly reverses. By how far the bar closed back inside, Spearman is −0.095 (p 0.048), so the fade is smaller when the bar closed farther back. By pierce depth the correlation is −0.03 (p 0.52). In the high-volume tertile the fade is −0.24 % (t −0.46), against +1.22 % and +1.29 % in the low and middle tertiles.
- **F5:** The calm high-side fade is not stable across time. 2020 is negative at −0.41 % (t −0.88, 128 cases). Of the 10 explore windows with enough cases, 3 are negative (w10 −0.59 %, w14 −0.57 %, w15 −1.03 %). Part of it is the calm market's own lean down: all calm bars held long lose −0.33 % over 24h (t −2.47, 4057 cases).
- **F6:** The other angles show nothing that stands out once you allow for the number of cells looked at. Bar-return deciles give one cell at t −2.73 out of 10. Hours give 4h-UTC bars at t −2.34 out of 6. The regime splits give the fade at t 2.63 in rising calm and the close above the high at t −2.21 in choppy agitated, out of about 40 cells. These are the extremes expected from roughly 100 tests.

## Ideas
- No ideas: The brief's stop-sweep reversal shows no lean back into the range on either side (F2), and the tested breakout continuation is too small for its cost (F1). The one cell that reaches t 2.8, a calm-market fade of a high-side sweep over 24h, is no more than the best of about 100 cells across situations, regimes, depth and volume tertiles, hours, years, coins and windows. It is also graded against the brief's claim (F4) and changes sign in 3 of 10 windows (F5), so it is not a finding I could write an idea on.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.g patterns
backtest: 103-01.g1.b1_range-multiple-lift-more-coins_1d
idea tested: 103-01.g1.b1_range-multiple-lift-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3545 USD
---
## Findings
- **F1:** In the explore half, the day's range against its 20-day average range does not order the next 5 days. On the choppy calm cases of the 5-day grid (offset 0, 72 cases), the Spearman correlation with the excess 5-day return is 0.137 (p 0.25). The top quarter minus the bottom quarter has a t of 0.36. On the other four grid offsets the correlation runs from -0.045 to 0.111, so the brief's graded range effect is not present on these bars.
- **F2:** Choppy calm cases on these coins were followed by a below-normal 5-day return: a mean excess of -1.80 % (t -1.63, 86 cases). It was negative on every grid offset (-1.15 % to -2.01 %) and in every year from 2016 to 2020. The one exception is 2021, at +0.21 % (40 cases).
- **F3:** Where the day closed in its range (close location) carries nothing: Spearman -0.010 (p 0.93), with quartile means flat from -1.63 % to -2.12 %. Splitting range by close location gives cells of 13 to 23 cases that differ by no clear amount (-0.42 % to -5.14 %).
- **F4:** Nearness to the 20-day high is the only feature positive on all five 5-day grid offsets, with Spearman 0.13 to 0.20, and on both 10-day offsets, at 0.29 and 0.16. Only one test clears a t of 2: the top-minus-bottom quarter at offset 0 (t 2.16, 72 cases), and that is after eight features were tried. It also repeats ideas the map already holds in this cell (035-01.b1 calm nearness to high; 067-02.b1.b1.d3 calm choppy month rise continues).
- **F5:** The book's in-regime losses sit in a few windows: w13 (-18.3 points over 61 coin-days), w4 (-10.4 over 5), w12 (-8.2 over 32) and w18 (-8.1 over 196). Its biggest gaining days followed wider days than its biggest losing days (range multiple 1.59 against 1.27). That gap rests on the 5 % tails of 442 bars, too few to support an idea.

## Ideas
- No ideas: Across 8 features, 5 grid offsets, coin, weekday, year and the book's extreme days, no pattern stood out from chance (n ≈ 86 cases). The only consistent one, nearness to the 20-day high (F4), is already held in choppy calm long by 035-01.b1 and 067-02.b1.b1.d3.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

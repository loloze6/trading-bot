---
line: 7.g patterns
backtest: 133-04.c3_broad-fall-continues_1d
idea tested: 133-04.c3_broad-fall-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4382 USD
---
## Findings
- **F1:** Tested the way step 5 tests (non-overlapping 5-day grid, return minus the coin's drift), a coin that fell over 3 days while at least two thirds of the other coins also fell went on to an unusual move of -2.34 % over the next 5 days. That is 444 cases on 128 days with t -1.96. Graded by the share of others down (0-25, 25-50, 50-75, 75-100 %), the means were +1.02, +0.69, +1.26 and -1.81 % (t -1.52 in the top bucket). So the further fall shows only in the broadest falls, and is not graded, and step 5's own cases gave +0.42 % in the short's favour with t 0.96 on 707 days.
- **F2:** The brief's contrast, a lone move continuing, does not show either. Own falls made "alone" had an unusual move of +0.82 % (t 0.55, 88 cases), and own rises made alone +0.42 % (t 0.21, 72 cases). On 1-day lookbacks, own rises with 0-25 % of others up had -2.32 % (t -1.30), the opposite of continuation.
- **F3:** No grading reads through. The Spearman correlations of the scaled next-5-day unusual move were 0.034 with the own 3-day return, 0.012 with the move relative to the others, 0.015 with the others' mean 3-day move and 0.033 with their mean 1-day move. Quintiles of the relative 3-day move ran +/-1.8 % with |t| ≤ 1.53 and no order.
- **F4:** Split by regime, broad 3-day falls continued most in falling calm: -4.21 % over 5 days, t -2.32, 80 cases on 38 days. Every other regime had |t| ≤ 1.9 with mixed signs (choppy agitated +2.24 %, falling agitated +0.60 %, rising agitated -3.96 %). This was one cell among about 100 compared over two rounds, and falling calm short is a cell the map already fills with 8 decline-fade strategies.
- **F5:** Split by year, broad 3-day falls had unusual moves of +0.09, -2.14, -2.24, -2.07 and -0.48 % in 2017 to 2021, all with |t| ≤ 1.26. Split by the depth of the coin's own fall (volatility-scaled terciles), they gave -0.04, -2.61 and +0.36 %. A deeper fall does not lead to a larger further fall.
- **F6:** The book's losses gather on weekends. Its active coin-days returned -0.32 % on Saturday (t -1.59, 709 days) and -0.40 % on Sunday (t -3.84, 688 days), against +0.07 % on Monday and Tuesday. The t is not clustered by day, and the coins of one day overlap, so it overstates the evidence. The book's worst 2 % of days came with the coin up +21.5 % on average, and its best 2 % with the coin down -15.8 %. Its tails are short squeezes and crashes, not the breadth signal.

## Ideas
- No ideas: Across breadth buckets on 1-, 3- and 5-day lookbacks, both directions, regimes, years, own depth, weekdays and the book's extreme days, nothing stands out from chance at this many looks. The one regime cell near t 2 (falling calm, F4) repeats decline-fade shorts the map already holds, and the weekend pattern (F6) is unclustered coin-days of a short book, not an independent effect.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

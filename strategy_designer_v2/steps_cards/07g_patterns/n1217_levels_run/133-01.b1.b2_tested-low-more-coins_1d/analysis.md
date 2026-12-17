---
line: 7.g patterns
backtest: 133-01.b1.b2_tested-low-more-coins_1d
idea tested: 133-01.b1.b2_tested-low-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4099 USD
---
## Findings
- **F1:** Across 1,855 non-overlapping 5-day cases, the 5-day move beyond the coin's normal drift (+1.77 %) falls step by step with the number of 90-day swing lows the close has just broken. A "broken" low here is one the close was above 5 days earlier and now sits up to 6 % under. The move is +0.44 % with none broken (1,564 cases), −1.21 % with 1 (172), −2.95 % with 2 (77, t −2.40), −5.61 % with 3 (30, t −3.04) and −7.12 % with 4 or more (12, t −2.32).
- **F2:** The effect is not chance across days or a by-product of the prior fall. With the cases of one day taken together, 2 or more broken lows give −3.80 % per case (t −2.63; 119 cases on 76 days), against +0.42 % with none (t 0.56; 1,486 cases on 409 days). In a regression with the past 5-day and 20-day returns as well, each extra broken low adds −1.64 % (t −2.48), while the 5-day return (t 0.05) and the 20-day return (t 0.46) add nothing.
- **F3:** The grading holds in both halves of the explore period and in every trend and agitation state. With 3 or more broken lows the move is −7.20 % in w1–9 and −5.47 % in w10–18. With 2 broken it is −2.82 % and −2.67 %. With 3 or more broken it is −6.93 % in falling, −7.19 % in choppy and −3.36 % in rising markets, and −6.00 % (agitated) and −5.85 % (calm). So it lives in no single regime.
- **F4:** The tested idea's own situation carries no reliable move. Step 5 found a short-side unusual move of +0.30 % per case (t 0.56, 356 days). In my grid, closes sitting just above 1, 2, 3 and 4 or more tested lows all show about −0.4 % (t −0.58 to −0.05; 250, 53, 20 and 6 cases). The book lost: Sharpe −0.17, −7.9 % a year. The bearish move comes after the level breaks, not on the approach to it.
- **F5:** How many times the broken level had been tested before the break adds only a weak, uncertain grading. The move is −1.70 % for a level with 1 tested low (171 cases), −2.28 % with 2 (69), −3.30 % with 3 (30) and −3.45 % with 4 or more (21), with no t beyond −1.9. What grades the move is mainly how many past lows the close has gone through.
- **F6:** The mirror case does not hold on these coins. Closes that broke up through 1 to 4 or more swing highs show moves of +3.04 %, +1.17 %, −0.48 % and +7.74 %, with no consistent direction (t −0.40 to 1.68). Only the downside has a graded effect.
- **F7:** Measured against the cost of a trade, the post-break effect is large. With 2 or more broken lows, the −3.80 % per 5 days is about 11 times the 0.33 % a trade cost this backtest. The tested idea's total move was −0.24 %, about 0.7 times the cost.

## Ideas
- `133-01.b1.b2.g1_broken-shelf-of-lows-continues` (from F1, F2, F3, F4, F7): When a coin's daily close falls through several of the swing lows it bounced from over the past 90 days (lows it was above 5 days earlier), it keeps falling over the next 5 days. The more of those past lows the close has broken in that time, the larger the fall.
- `133-01.b1.b2.g2_break-of-worn-support-continues` (from F1, F2, F5): When a coin's close breaks below a low it has bounced from several times over the past 90 days, it falls further over the next 5 days. The more times that low had been tested before the break, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

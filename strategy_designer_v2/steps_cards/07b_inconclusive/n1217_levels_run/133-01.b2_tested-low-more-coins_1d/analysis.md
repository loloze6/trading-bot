---
line: 7.b inconclusive
backtest: 133-01.b2_tested-low-more-coins_1d
idea tested: 133-01.b2_tested-low-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5846 USD
---
## Findings
- **F1:** The supporting check could not be computed: in the explore half, 80 % of the 157 short cases sit at the forecast's cap (|forecast| = 20, the median, with only 32 distinct values). The "above the median" group is therefore empty, and step 5's check returned None. The inconclusive status comes from a capped grade, not from a move of the wrong sign.
- **F2:** Where a grade can be read, it runs against the idea. The lowest third of |forecast| (which holds every case under the cap) has an unusual 5-day move of +2.86 % (t 2.33). The middle third has +1.03 % (t 0.92) and the highest third −0.70 % (t −0.54). The Spearman correlation of |forecast| with the move is −0.02. More tests of the low do not bring a larger fall.
- **F3:** The fall does not last, against the brief's claim that the price keeps moving beyond the level. The unusual move is +0.11 % at 1 day (t 0.33), +0.29 % at 3 days, +1.06 % at 5 days (t 1.41, 142 case-days), +0.14 % at 10 days (t 0.11) and −2.71 % at 20 days (t −0.95).
- **F4:** The effect is not held by any regime that can be named, any coin or any period. By agitation, it shows only on unsettled-agitation days ("unknown": +3.53 %, t 3.22, 54 cases), where a regime strategy holds no position. Calm days give +0.41 % (t 0.41, 87 cases) and agitated days −3.66 % (t −1.46, 16 cases). By trend, falling days give +1.65 % (t 1.44) and choppy days +0.03 %. By coin, DOGE carries it (+10.7 %, t 3.62, 8 cases), while LTC, the largest coin (59 cases), gives +0.09 % and XMR −1.83 %. By year it flips sign: 2017 −2.50 % (t −1.92), 2018 +6.92 % (t 2.61), 2020 −1.07 %.
- **F5:** The effect is too small to trade. Per case, the total move of +0.33 % is 1.0 times the 0.33 % cost of a trade. The book's Sharpe is −0.40 (−1.30 against holding), with a yearly return of −9.1 % over 10.58 years.

## Ideas
- No ideas: The test already used every coin and fold available, and the effect cannot be located: the fall is not graded by the number of tests (F2), fades within 10 days instead of running on (F3), and shows only in a few coins, years or unsettled-agitation days that no idea can name (F4); so the theme's effect is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

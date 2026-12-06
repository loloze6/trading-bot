---
line: 7.g patterns
backtest: 102-01_closeness-to-mean-in-swings_1d
idea tested: 102-01_closeness-to-mean-in-swings
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4762 USD
---
## Findings
- **F1:** In rising agitated markets the explore half holds only 115 non-overlapping 5-day cases on three coins (ETH 50, XMR 38, XRP 27), and their mean excess 5-day return is +0.25 % with t 0.18, so the regime itself shows no edge over holding.
- **F2:** The tested forecast does not grade the next 5 days. On the 5-day grid at offset 0, its top third earned −1.58 % excess against +0.86 % for its bottom third (t −0.61). Across the five grid offsets its top-minus-bottom t runs from −0.81 to +0.22, and its rank correlation from −0.01 to +0.11.
- **F3:** The case results swing by window more than by anything the idea measures: mean excess 5-day return was +5.31 % in w16 (50 cases), −7.51 % in w17 (31 cases), −0.94 % in w15 (24) and +1.82 % in w14 (10). The book's result is therefore set by which agitated uptrend it sat in, not by closeness to the mean.
- **F4:** The strongest pattern among the 10 bar features tried was short-term versus 30-day volatility (10-day swing over 30-day swing). The top third earned +4.99 % excess and the bottom third −3.53 % (t 2.02, rho 0.23, p 0.03, 91 cases). It does not stand out once the number of angles is counted: across grid offsets its t was 2.02, 1.88, 1.39, 0.78 and 1.16. It held in ETH (rho 0.26) and XRP (0.33) but not in XMR (−0.03), and was negative in w17 (−0.09).
- **F5:** Every other feature graded nothing: the 1-, 5- and 20-day returns, the range, the close location, the distance from the 20-day high and the relative volume all had top-minus-bottom t between −0.62 and 1.73.
- **F6:** Weekday patterns did not survive scrutiny. Thursday cases showed +6.03 % excess against −6.48 % on Sunday, with 15 to 20 cases per day. The book's mean daily return by weekday ranged only from −5.6 to +7.8 bps, with no pattern that matches the coins' weekday returns.

## Ideas
- No ideas: Across ten bar features, five grid offsets, coins, windows and weekdays in only 115 independent rising-agitated cases on three coins, nothing stood clearly apart from chance. The best candidate, a rising short-term volatility ratio (t 2.02), weakened at other grid offsets and failed on XMR and in w17.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

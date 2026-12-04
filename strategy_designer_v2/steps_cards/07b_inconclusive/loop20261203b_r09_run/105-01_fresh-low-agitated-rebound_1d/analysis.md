---
line: 7.b inconclusive
backtest: 105-01_fresh-low-agitated-rebound_1d
idea tested: 105-01_fresh-low-agitated-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3709 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but falls short of the bar: the day-clustered slope t of the 5-day excess return on the low's freshness is +1.54 on 465 grid cases over 198 days, and the top-minus-bottom-third difference is +1.85 % (passed).
- **F2:** The explore half holds little of the situation: only 4 coins (BCH, BTC, LTC, XMR) have falling agitated bars, 350 coin-days in all, and only 68 cases on the 5-day grid. That is too few for a slope of this size (0.34 % per day of freshness at 5 days) to clear t 2 once one day's cases are pooled; the 1-day slope t drops from 2.36 on 348 cases to 1.42 on 167 pooled days.
- **F3:** Most of the evidence comes from one window. W17 (2021) holds 52 % of the regime's coin-days and gives a 5-day slope t of +3.21 (37 cases) and a 1-day slope t of +4.21 (183 cases). The other windows together give t +0.68 (31 cases) and +0.15 (165 cases). They are on the predicted side but too small to read.
- **F4:** The grading has the same sign in every coin. The 5-day slope t is +1.73 for BCH, +0.19 for BTC, +1.64 for LTC and +2.63 for XMR. The mean 5-day excess after a low 2 days old or less is +13.2 %, +17.4 % and +15.2 % in BCH, LTC and XMR, against +0.4 % to +2.3 % after a low 11 days old or more.
- **F5:** Freshness grades the rise more cleanly than the brief's alternatives. The 5-day excess by depth tercile above the 30-day low is +4.35 %, +2.46 % and +2.58 %, and by 20-day return tercile it is +4.73 %, +1.88 % and +2.75 %; neither is monotonic. By freshness bucket, the 5-day excess falls from +15.3 % (low set today) and +10.7 % (3-5 days) to +0.1 % (21-29 days).
- **F6:** The size measured on the signal cases cannot be told from 0: an unusual move of -0.18 % (t -0.21, 126 days) and a total move of +0.27 %, which is 0.8 times the 0.34 % cost of a trade. Whether the book can pay depends on the graded slope holding on more cases, not on the average case.

## Ideas
- `105-01.b1_fresh-low-rebound-more-coins` (from F1, F2, F3, F4): In a falling, agitated market, the fewer days since the coin set its lowest low of the past 30 days, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

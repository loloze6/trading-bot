---
line: 7.b inconclusive
backtest: 033-01.d2_falling-agitated-fall-rebound_1d
idea tested: 033-01.d2_falling-agitated-fall-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3879 USD
---
## Findings
- **F1:** At the plan's one-day horizon the effect points the way the idea predicts but is too weak to clear the bar: step 5's slope t is 1.12 over 1187 cases on 576 days, the unusual move is +0.02 % (t 0.09). In the explore windows, down days in the falling agitated regime give a one-day slope of 166 bp per usual move, with a day-clustered t of 1.28 (158 cases, 70 days).
- **F2:** The same down days show a graded rebound that keeps building after the first day. On the overlapping samples the day-clustered slope t is 1.28 at 1 day, 2.88 at 2 days, 3.38 at 3 days and 3.28 at 5 days. On the non-overlapping grid, the 3-day slope is 985 bp per usual move, with a t of 4.24 (43 cases, 23 days).
- **F3:** The rebound grows step by step with the size of the fall over 3 days. The excess move is −0.76 % (t −1.09, 84 cases) for falls under 0.5 usual moves, +2.35 % (t 2.36, 51 cases) for 0.5 to 1, and +5.34 % (t 2.71, 21 cases) for 1 to 1.5. The larger half of falls gains +3.41 % against −0.96 % for the smaller half.
- **F4:** Over 3 days the graded effect is broad, not carried by one coin or one year. The 3-day slope t is positive on all 5 coins with regime days (BCH 2.91, LTC 2.86, XMR 3.40, XRP 1.27, ZEC 0.97) and in all 3 years (2019 0.46, 2020 1.54, 2021 4.16). At one day, XRP (−0.05) and ZEC (−0.01) show no slope at all.
- **F5:** The one-day test is also short of cases where the effect is largest. Only 11 % of the coins' days are in the regime, only 23 explore-half falls exceed one usual move, and the record ran on 12 coins while 19 have daily data in the folds. Across every regime, down days still show a graded one-day rebound (t 2.13 over 2016 cases), so more coin-days would sharpen the one-day reading.
- **F6:** One-day cases cannot pay for a trade, and three-day cases can. Per case, the one-day total move is +0.12 %, against a cost of 0.33 % per trade (0.4 times the cost). On the 3-day grid the total move per case is +2.01 %, about 6 times that cost.

## Ideas
- `033-01.d2.b1_fall-rebound-all-coins` (from F1, F5): In a falling, agitated market, the larger a coin's one-day fall measured against the standard deviation of its daily returns over the past 30 days, the larger its rise over the next day.
- `033-01.d2.b2_outsized-fall-three-day-rebound` (from F2, F3, F4, F6): In a falling, agitated market, the larger a coin's one-day fall measured against the standard deviation of its daily returns over the past 30 days, the larger its rise over the next three days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

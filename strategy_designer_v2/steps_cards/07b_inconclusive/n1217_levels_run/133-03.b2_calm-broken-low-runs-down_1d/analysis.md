---
line: 7.b inconclusive
backtest: 133-03.b2_calm-broken-low-runs-down_1d
idea tested: 133-03.b2_calm-broken-low-runs-down
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4019 USD
---
## Findings
- **F1:** The verdict's result points the way the idea predicts but falls short of the bar. The mean excess 10-day fall is +1.17 % with t 1.32 over 357 cases on 280 days. In the explore half alone, the same kind of short-bet cases fall +4.3 % beyond the drift over 10 days (t 3.20, 78 cases, 74 days). So the effect is weaker in the check-half windows, and the full sample is too thin to separate it from 0.
- **F2:** The effect shows only from 10 days on. The excess fall is +0.43 % at 3 days (t 0.48, 84 cases) and +1.1 % at 5 days (t 1.06). It reaches +4.3 % at 10 days (t 3.20) and +6.4 % at 20 days (t 2.99, 70 cases). Measured on the plan's own signal (a rise of the forecast of 2 points or more), it is +3.5 % at 10 days (t 2.13, 66 cases) and +7.2 % at 20 days (t 3.26, 61 cases).
- **F3:** The effect is mixed across windows. Windows w9, w10 and w12 carry it (+14.5 %, +7.2 %, +7.6 %, t 2.0 to 11). Windows w13, w14 and w15 go against it (-26.8 %, -8.6 % with t -7.2, and -6.1 % on 1 to 3 cases each).
- **F4:** Much of the fall is the coin's drift turning against the short. The total 10-day move without removing drift is only +1.9 % (t 1.41) in the explore half, and +0.40 % per case in the verdict. That is 1.2 times the 0.33 % cost of a trade, against 3.5 times for the unusual move.
- **F5:** The grading holds in the middle but fails at the top. The forecast's quartiles q1 to q3 fall +5.2 %, +6.2 % and +6.1 % (t about 2.0 to 2.2), but the largest quartile q4 falls -0.13 % (t -0.07). Across the cases, |forecast| and the 10-day excess fall have a Spearman correlation of -0.18. The deepest third under the level (mean depth 8.2 %) falls +3.5 % (t 1.57), less than the middle third (+6.0 %, t 2.62).
- **F6:** The bounce count grades the effect better than the depth does, up to 4 bounces. Lows tested 2 times or fewer fall +2.6 % (t 1.44), 3 bounces +4.0 % (t 1.51), and 4 bounces +12.4 % (t 3.16, 10 cases). Over 20 days the counts go +5.1 %, +9.3 % and +16.6 % (t 2.63). Lows with 5 or more bounces fall less (+2.8 % at 10 days).

## Ideas
- `133-03.b2.b1_calm-broken-low-more-coins` (from F1, F3): In a calm market, when a coin closes below a low it had bounced from several times over the past 90 days, it keeps falling over the next 10 days, and the more often that low had held before, the larger the further fall.
- `133-03.b2.b2_calm-broken-low-twenty-days` (from F2, F6, F4): In a calm market, when a coin closes below a low it had bounced from several times over the past 90 days, it keeps falling over the next 20 days, and the more often that low had held before, the larger the further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

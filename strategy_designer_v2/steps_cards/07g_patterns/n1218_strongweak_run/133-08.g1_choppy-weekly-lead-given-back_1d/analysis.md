---
line: 7.g patterns
backtest: 133-08.g1_choppy-weekly-lead-given-back_1d
idea tested: 133-08.g1_choppy-weekly-lead-given-back
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4930 USD
---
## Findings
- **F1:** In a choppy market, a coin's 7-day lead over the other coins' average was given back over the next 7 days on every one of the seven start offsets of the 7-day grid: mean fade +1.66 % (t 2.81, 185 cases) at offset 0, and +1.43 %, +1.66 %, +0.17 %, +0.86 %, +0.72 % and +1.31 % on the others (t 2.19, 2.36, 0.36, 1.45, 1.43, 2.43). In falling and rising markets the sign changed from one offset to the next (falling from -0.39 % to +0.30 %, rising from -1.40 % to +1.20 %).
- **F2:** In a choppy market the give-back peaks at a 7-day horizon and a 1- to 2-week lookback. With a 10-day lead it is +1.92 % (t 3.26, 167 cases); with a 5-day lead +1.67 % (t 2.41), a 7-day lead +1.66 % (t 2.81) and a 14-day lead +1.15 % (t 2.08). Over 3 days the same leads give only +0.08 % to +0.52 % (t ≤ 1.79), and over 14 days the t stays under 1.9. A gap graded by its own 60-day z-score gives +1.97 % (t 3.27) at 7 days and +1.99 % (t 2.99) at 10 days.
- **F3:** Across all regimes together, the 7-day give-back sits on the leader side when the gap is measured in the coin's own daily swings (gap / (60-day daily std × √7)). In the top sextile (mean 1.06 swings ahead), the coin then trails its peers by -2.75 % over 7 days (t -2.49, 136 cases), and its own price moves -0.67 % in the top quintile. In the bottom sextile (0.99 swings behind) it beats them by only +0.15 % (t 0.14). The pooled fade is +1.00 % (t 2.50, 816 cases).
- **F4:** The choppy give-back is weak in the explore half's early windows and strong in its late ones. It is -0.78 % on 32 cases in w1–w12 and +2.17 % on 153 cases in w13–w18. The tested book's per-case total move, +0.40 %, is only 1.2 times the 0.34 % cost of a trade, against roughly 1.7–2.7 % for the stronger graded readings above.
- **F5:** Two other angles gave no finding.

## Ideas
- `133-08.g1.g1_choppy-swing-scaled-lead-give-back` (from F1, F2, F4): In a choppy market, a coin whose 10-day return has run further ahead of the other coins' average 10-day return, measured in units of its own usual daily swing, gives that lead back against them over the next 7 days, and one that has fallen further behind catches up. The wider the gap in its own swings, the larger the move back.
- `133-08.g1.g2_unusual-weekly-leader-falls-back` (from F3, F2): A coin whose 7-day return has run further ahead of the other coins' average 7-day return, measured in units of its own usual daily swing, falls back against them and in its own price over the next 7 days. The further ahead in its own swings, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

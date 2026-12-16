---
line: 7.c no effect
backtest: 098-02.g2.g1_clean-full-body-close-fade_1d
idea tested: 098-02.g2.g1_clean-full-body-close-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4550 USD
---
## Findings
- **F1:** The tested situation is too rare to measure here: in the explore half, rising-calm 3-day grid bars with a full up body (body ≥ 0.9 of the range) number only 9, with a mean unusual 3-day return of -0.57 % (t -0.38). The full test had 43 cases with an unusual fall of +0.51 % (t 0.59), and the strength-versus-fall Spearman was -0.21, so the marubozu form carries no measurable effect.
- **F2:** A clean close at the high does no better than a close with some upper shadow. Over 2 days, up days with an upper shadow ≤ 0.05 of the range move -0.95 % unusual (t_day -0.67, n 32); shadows of 0.05–0.15 move -1.07 % (t -1.34, n 59); shadows of 0.15–0.3 move -1.04 % (t -1.38, n 60). Only long rejection wicks (> 0.3) are followed by a rise, +0.29 % (n 95). The idea's "no rejection above" condition points the wrong way.
- **F3:** In rising calm markets, the give-back follows the size of the rise against the coin's recent daily swing (z = return / prior 20-day swing). Over 2 days, z in 0.5–1.5 is followed by -1.40 % unusual (t -2.50, n 105); over 3 days the fall grows from -0.36 % (z 0–0.5, n 70) to -1.06 % (z 0.5–1, n 35), -1.97 % (z 1–1.5, n 28) and -2.03 % (z 1.5–2.5, n 19). The Spearman of z with the unusual move is -0.125 (p 0.008, n 445) over 2 days and -0.138 (p 0.019, n 288) over 3 days.
- **F4:** Rise size and close location compound over 2 days: on up days, z × close location against the unusual 2-day move has Spearman -0.129 (p 0.043, n 246). Up days with z > 0.5 and a close at 0.6–0.95 of the range fall -1.12 % unusual (t_day -1.84, n 105; total -0.66 %), while closes below 0.6 of the range give nothing (-0.04 %, n 54).
- **F5:** The give-back is short-lived and reverses at both extremes. The very largest rises (z > 2.5) continue over 2 days, +2.91 % (t 1.21, n 16). Over 5 and 10 days, the Spearman of z with the move turns positive, +0.165 (p 0.031) and +0.237 (p 0.030), so the trend resumes within a week.
- **F6:** The 2-day give-back is uneven across periods and coins, so it is not yet robust.
- **F7:** The 2-day give-back after moderate scaled rises (about 1–2 % per case) is 3 to 7 times the 0.30 % cost of a trade. The tested marubozu's total move, +0.09 %, was 0.3 times that cost.

## Ideas
- `098-02.g2.g1.c1_scaled-rise-strong-close-two-day-fade` (from F2, F3, F4, F7): In a rising, calm market, a day whose rise is large against the coin's daily swing over the past 20 days, and that closes in the upper part of its range, is followed by a fall over the next two days. The larger the rise against that usual swing, and the nearer the close to the high, the larger the fall.
- `098-02.g2.g1.c2_scaled-rise-three-day-give-back` (from F1, F3, F5, F7): In a rising, calm market, a day whose rise is large against the coin's daily swing over the past 20 days is followed by a fall over the next three days, larger the larger that scaled rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

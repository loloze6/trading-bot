---
line: 7.b inconclusive
backtest: 134-01.g1.b1.g1.d1.d2.b2_sharper-unbounced-fall-deeper-slide_1d
idea tested: 134-01.g1.b1.g1.d1.d2.b2_sharper-unbounced-fall-deeper-slide
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3479 USD
---
## Findings
- **F1:** Step 5's slope across all windows is on the predicted side but short of the bar (slope 0.070, day-clustered t 1.41, 122 cases on 68 days), and its supporting move is clearly positive (unusual move +4.64 %, t 2.05, strength 0.183 of a 23.8 % usual move). The total move per case (+2.98 %) is 9.7 times the 0.31 % trade cost, so cost does not explain why the answer is unclear.
- **F2:** On the explore half (w1 to w18), the graded effect shows strongly. First case per coin per 20-day cell: slope of the short-signed drift-adjusted 20-day move on fall size 0.254, t 4.08, 22 cases, mean move +15.8 % (t 4.03). Using every condition bar gives the same reading (slope 0.245, t 4.14, 26 bars). The weak full-data slope therefore comes from the check half, which has more coins and windows, and the explore half's cases are few.
- **F3:** The explore-half effect grows with the fall's sharpness. Falls of 2 to 2.5 usual moves are followed by +6.6 % (13 cases), 2.5 to 3 by +21.8 % (6 cases), and 3 to 4 by +43.9 % (3 cases). It also grows with the horizon: +6.3 % at 5 days (t 2.95), +8.7 % at 10 (t 3.55), +15.8 % at 20 (t 4.03). This matches the idea as stated.
- **F4:** The explore-half effect does not depend on one coin. Leaving out LTC keeps slope 0.256 (t 3.47, 13 cases); leaving out XMR keeps 0.253 (t 2.10, 13 cases). Only LTC (9 cases) and XMR (9 cases) give enough cases to read on their own.
- **F5:** By trend, the explore-half effect is clearest in falling calm (13 cases, mean +19.7 %, slope t 3.40). Rising has mean +14.5 % but slope t 0.67 on 5 cases. Choppy is weakest (mean +5.0 %, slope t 0.94, 4 cases). These subgroups are too small to narrow the idea to one trend.
- **F6:** The depth of the two-day slide below the fall day's close adds nothing to the later fall (20-day slope on slide −0.036, t −0.83; correlation with the move −0.18). The sharpness of the fall, as the idea states, is the graded part.

## Ideas
- `134-01.g1.b1.g1.d1.d2.b2.b1_sharper-unbounced-fall-more-coins` (from F1, F2, F3, F4): In a calm market, after a one-day fall that is sharp against the coin's usual daily move and a close two days later below that fall day's close, the sharper that one-day fall was (in usual daily moves), the larger the coin's fall over the next twenty days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

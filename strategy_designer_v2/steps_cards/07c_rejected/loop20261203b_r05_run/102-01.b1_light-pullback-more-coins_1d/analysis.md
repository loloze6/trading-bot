---
line: 7.c no effect
backtest: 102-01.b1_light-pullback-more-coins_1d
idea tested: 102-01.b1_light-pullback-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3773 USD
---
## Findings
- **F1:** At the plan's 5-day horizon the volume fade does not grade the resumption. Over 138 pullback cases in rising calm, the Spearman correlation between the log ratio of advance volume to pullback volume and the 5-day excess return is 0.071 (t 0.80 on 128 non-overlapping cases). The 5-day excess return is +0.17 % for heavy-volume terciles, +1.11 % for mid and +0.59 % for light. This matches step 5's light-minus-heavy t of -0.07 and its unusual move of -0.18 % per case (t -0.39).
- **F2:** Read over 10 days instead of 5, the tested idea's gradient appears. On 64 non-overlapping 10-day pullback cases, the Spearman correlation between the volume fade and the 10-day excess return is 0.44 (t 3.86). In volume terciles on the 5-day grid, the 10-day excess return is -2.99 % after heavy-volume pullbacks (40 cases), against +4.92 % for mid (42) and +2.58 % for light (35).
- **F3:** What the market did instead is continuation that grows the closer the coin still sits to its high. The 5-day excess return is +1.94 % for the shallowest third of pullbacks and -0.37 % for the deepest third. Over 10 days these are +6.72 % and -4.19 %, with a Spearman correlation between depth and the 10-day return of 0.37 (t 3.43, 64 cases). Grid bars sitting at the 10-day high itself gain +4.90 % over 5 days (29 cases) and +7.36 % over 10 days (14), against +0.63 % and +1.12 % for pullback bars.
- **F4:** The continuation also shows in the prior run. The top third of 10-day returns gains +4.33 % in excess over the next 5 days (day-clustered t 2.35, 53 cases), against +1.00 % for the bottom third. Depth scaled by recent volatility gives a weaker rank correlation with the 10-day return (0.23, t 2.08) than raw depth does.
- **F5:** Deep pullbacks on light volume kept falling, -7.70 % over 5 days in that cell, against +2.18 % for shallow light pullbacks. Within the shallowest third, all three volume terciles gain between +1.66 % and +2.18 % over 5 days. Depth carries the outcome, and volume alone does not.
- **F6:** The pattern is thin and uneven across coins and years. BTC's shallow-minus-deep spread over 10 days is +2.68 % and ETH's is +4.70 %, but ZEC runs the other way (+13.67 % deep against -1.12 % shallow). The 5-day volume correlation flips sign by year (-0.52 in 2016, +0.29 in 2019). Any amended idea needs the check half to confirm it.

## Ideas
- `102-01.b1.c1_light-pullback-resumes-slower` (from F1, F2): In a rising, calm market, when a coin has pulled back from its 10-day high, the lower the average daily volume of the pullback days (from that high to today's close) compared with the average daily volume of the 10 days of advance that led up to that high, the larger the coin's rise over the next 10 days.
- `102-01.b1.c2_shallow-pullback-keeps-rising` (from F3, F4, F5): In a rising, calm market, the closer a coin's close sits to its 10-day high after a pullback (the shallower its fall from that high), the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

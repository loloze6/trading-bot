---
line: 7.c no effect
backtest: 097-02_range-widening-precedes-decline_1d
idea tested: 097-02_range-widening-precedes-decline
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4058 USD
---
## Findings
- **F1:** In rising calm markets, the more the 10-day range had widened against the 90-day range, the more the coin rose: the plan's size-weighted short-direction excess was -0.48 % (t -0.48, 153 days, 263 cases), and the unusual move per case was -1.40 % in the short's direction (t -1.48, 174 days), so widened coins beat their 5-day drift by about 1.4 %.
- **F2:** The gradient also points the wrong way on the short side: the larger half of shorts did 1.53 % worse than the smaller half. By quintile of widening at 5 days, the widest quintile shows -1.35 % excess (t -1.09, 36 cases), against +4.03 % (t 1.33) in the next one down, so the widest ranges bring no reliable fall.
- **F3:** There is no horizon where widening predicts a fall. The Spearman correlation of widening with later excess return is -0.006 at 1 day (924 cases), -0.065 at 3 days (304), -0.106 at 5 days (p 0.16, 181) and -0.193 at 10 days (p 0.068, 90). The 10-day slope comes from the shrinking end, where the narrowest quintile has +5.57 % excess (t 2.04, 18 cases); the widest quintile has only -1.10 % (t -0.33, 18 cases). That is a long-side effect, outside this research's short box.
- **F4:** The direction of the move during the widening does not rescue the short side. At 5 days, widening after a 5-day fall gave +0.47 % excess (t 0.24, 41 cases) and widening after a 5-day rise gave +0.87 % (t 0.68, 48 cases). Across all rising-calm grid bars, the top quintile of 5-day past return (+12.4 %) went on to +3.64 % excess (t 1.98, 35 cases): continuation, not a fall.
- **F5:** The widening cases are not short-positive in any stable part of the data. By coin, the 5-day excess was BTC -0.21 % (33 cases), ETH +1.12 % (33), XMR -1.20 % (13) and ZEC +8.12 % (6). By window, only w13 leaned short (-5.43 %, t -1.70, 9 cases), while w15 went the other way (+3.06 %, t 1.78, 17 cases).
- **F6:** The book confirms what the market did. Its Sharpe on the regime's days was -0.94, its Sharpe minus holding's was -1.86, it lost 38.9 % a year, and it earned -22.3 bps a day on days in a position. The total move per case was -2.15 % against the short, 7.3 times a trade's 0.30 % cost on the wrong side.

## Ideas
- No ideas: In rising calm markets a widening daily range is followed by a rise above the coin's drift at every horizon from 1 to 10 days, on either past direction, and on no coin or window with a reliable fall (F1–F5). The brief's own failure case, "widening swings bring no fall beyond the coin's drift", is met, so the theme's short-side effect is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

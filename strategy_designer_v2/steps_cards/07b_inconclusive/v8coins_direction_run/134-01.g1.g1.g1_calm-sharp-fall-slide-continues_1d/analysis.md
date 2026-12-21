---
line: 7.b inconclusive
backtest: 134-01.g1.g1.g1_calm-sharp-fall-slide-continues_1d
idea tested: 134-01.g1.g1.g1_calm-sharp-fall-slide-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2408 USD
---
## Findings
- **F1:** The test's result is on the predicted side but just short of the bar: the weighted mean short-side 10-day excess is +2.53 % with t 1.97 (158 cases, 86 days). In the explore half, slide cases have a +6.9 % 10-day excess (t 1.95, 33 cases, 22 days, 76 % hit), while sharp calm falls that rebounded have +0.7 % (t 0.20, 36 cases, 22 days), so the separation the brief claims is there.
- **F2:** Few cases reach the test, which makes it too small rather than wrong. In the explore half the 33 cases fall on 5 coins only (XMR 13, LTC 12, XRP 5, DOGE 2, TRX 1), because most of the 12 coins ran in only 1 to 5 of the 18 windows. Coins in the data across all four folds (BTC, ETH, ZEC) or in folds A and D (LINK, SOL, UNI, AAVE, INJ) were not in the test at all.
- **F3:** The effect grows with the horizon and stays on the predicted side throughout. The cases' short-side excess is +3.5 % at 3 days (t 1.43), +6.9 % at 10 days (t 1.95), +10.8 % at 15 days (t 2.35) and +12.8 % at 20 days (t 2.17), against rebounds at +0.7 % (t 0.20) to +10.7 % (t 1.66).
- **F4:** The grading within the slides is weak. Among cases, the Spearman correlation of slide depth with the 10-day excess is 0.04, and the terciles are not monotone (deep +6.6 %, mid +14.0 %, shallow +3.4 %). Across all sharp calm falls, rebounds included, it is 0.39, so the gap between sliding and rebounding carries the effect more than how deep the slide goes.
- **F5:** The effect is concentrated in calm markets that are also falling: +10.5 % 10-day excess (t 2.47, 20 cases, 14 days, 85 % hit). In rising calm it is +0.4 % (t 0.08, 9 cases) and in choppy calm +3.7 % (t 0.89, 4 cases). Rebounds in falling calm show +0.03 % (t 0.01, 19 cases).
- **F6:** The size is far above cost. The total move of +2.40 % per case is 7.8 times the 0.31 % cost of a trade, and the unusual move of +3.09 % (strength 0.207, t 2.09) is 10.0 times it. The idea is not limited by cost; it is limited by how sure the result can be with this many cases.

## Ideas
- `134-01.g1.g1.g1.b1_calm-slide-on-more-coins` (from F1, F2, F6): In a calm market, after a one-day fall that is sharp against the coin's usual daily move, the further the coin's close two days later sits below the fall day's close (in usual daily moves), the larger its fall over the next ten days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

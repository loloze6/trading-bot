---
line: 7.b inconclusive
backtest: 134-01.g1.b1.g1.d1.d2.b1_fresh-slide-all-coins_1d
idea tested: 134-01.g1.b1.g1.d1.d2.b1_fresh-slide-all-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4240 USD
---
## Findings
- **F1:** The test is inconclusive because its supporting check could not be computed, not because the effect is weak. The forecast is pinned at its -20 limit on 88 % of short bars (15 of 17 in the explore half), and both median halves of |forecast| start at -20. The larger-versus-smaller split was therefore undefined ("None, passed: False"), while the main measure stood at +5.83 % with t 2.00 on 75 cases over 43 days.
- **F2:** The effect itself is clear. In falling calm, a sharp fall (at least 2 usual daily moves) followed by a lower close two days later gives a short-direction excess 20-day return of +19.7 % (t 3.65, 17 events, 13 days) and +11.6 % over 10 days (t 3.27). A sharp fall that rebounds instead gives only +2.0 % (t 0.49, 16 events, 10 days), which is the contrast the brief predicts.
- **F3:** The tested idea's two gradings do not appear in falling calm slides. Slide depth below the fall day's close has a Spearman of -0.16 with the 20-day excess, and its terciles give +24.5 %, +13.9 % and +19.9 %. The prior 60-day fall has a Spearman of +0.13, with terciles of +24.4 %, +8.3 % and +26.0 %, so it is not monotonic and does not favour younger declines.
- **F4:** The sharpness of the fall day does grade the outcome. In falling calm slides its Spearman with the 20-day excess is +0.54, and the sharpest-fall tercile (3.0 to 7.3 usual moves) gives +36.7 % (t 4.55) against +15.2 % (t 3.04) and +8.3 % (t 1.47) for the milder terciles. In the explore half's tested cases, the deeper-fall half gives +32.0 % against +17.8 %.
- **F5:** The slide effect is not limited to falling trends. Across calm markets of any trend, slides after a sharp fall give +17.1 % over 20 days (t 4.12, 29 events, 22 days). This includes choppy calm (+6.9 %, t 2.42) and rising calm (+19.0 %, t 2.82), so the brief's own regime holds almost twice the cases of falling calm alone.
- **F6:** No more data is available for the idea as tested. It already ran on all 19 coins over folds A to D. The explore-half effect is carried by LTC (+19.0 %, 9 events) and XMR (+27.0 %, 5 events), and it is positive in each of windows w8, w9 and w12 (+10.8 %, +40.5 %, +13.8 %).

## Ideas
- `134-01.g1.b1.g1.d1.d2.b1.b1_sharper-fall-deeper-slide` (from F1, F2, F3, F4, F6): In a falling, calm market, after a one-day fall that is sharp against the coin's usual daily move and a lower close two days later, the sharper that one-day fall (in usual daily moves), the larger the coin's fall over the next twenty days.
- `134-01.g1.b1.g1.d1.d2.b1.b2_calm-failed-rebound-fall-graded` (from F2, F4, F5, F6): In a calm market, after a one-day fall that is sharp against the coin's usual daily move and a lower close two days later, the sharper that one-day fall (in usual daily moves), the larger the coin's fall over the next twenty days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

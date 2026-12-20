---
line: 7.b inconclusive
backtest: 134-01.g1.b1.g1.d1.d2_fresh-slide-falls-further_1d
idea tested: 134-01.g1.b1.g1.d1.d2_fresh-slide-falls-further
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4083 USD
---
## Findings
- **F1:** Step 5's main measure is on the side the idea predicts but stops just short of the bar: the mean short-direction 20-day excess move is +6.00 % with t 1.99998 over 81 cases on 45 days. The supporting slope on the forecast's size is −0.0033, so the forecast's grading did not pass either.
- **F2:** The slide depth, which carries the forecast's first term, does not grade the later fall. On calm-market slid cases the slope of the 20-day short excess move on the slide (in usual moves) is 0.003 (t 0.09, Spearman −0.12, 25 cases). In falling calm it is −0.060 (t −0.71, 14 cases). By slide tercile in falling calm the mean is 16.1 % for the deepest, 19.5 % for the middle and 11.7 % for the shallowest.
- **F3:** The decline-youth term, the forecast's second term, is mixed. In falling calm the 60-day-depth terciles give +27.6 % (young, 5 cases), +7.3 % (middle) and +16.6 % (old). The Spearman correlation of the 60-day depth with the 20-day short excess move is −0.03.
- **F4:** The sharpness of the first one-day fall grades the later fall strongly, in the idea's direction. In calm markets the slope of the 20-day short excess move on the fall's size in usual moves is −0.096 per usual move (t −4.06, Spearman −0.38, 25 cases). In falling calm it is −0.101 (t −3.52, Spearman −0.62, 14 cases). The sharpest third averages +27.0 %, against +7.9 % and +9.3 % for the other two thirds.
- **F5:** The failed-rebound effect holds across calm markets, not only falling calm. Calm slid cases average +15.2 % over 20 days (t 3.51, 25 cases on 17 days): falling +17.9 % (14 cases), rising +16.2 % (6) and choppy +6.6 % (5). In falling calm, sharp falls that rebounded average only +2.7 % (t 0.78, 14 cases).
- **F6:** The cases are few and concentrated. Of the 25 calm slid cases, 20 are on LTC (mean +22.1 %) and XMR (+13.5 %), the rest on 4 coins with 1 to 2 cases each. Both halves of the windows point the same way: w1–w9 +20.2 % (t 2.44, 10 cases) and w10–w18 +12.0 % (t 1.72, 4 cases). So the result is limited by the number of cases, and the backtest ran on only 7 of the brief's coins.

## Ideas
- `134-01.g1.b1.g1.d1.d2.b1_fresh-slide-all-coins` (from F1, F5, F6): In a falling, calm market, after a one-day fall that is sharp against the coin's usual daily move, the lower the coin's close two days later sits against the fall day's close (in usual daily moves), the larger the coin's fall over the next twenty days. The less the coin had already fallen over the preceding sixty days, the larger that fall.
- `134-01.g1.b1.g1.d1.d2.b2_sharper-unbounced-fall-deeper-slide` (from F2, F4, F5): In a calm market, after a one-day fall that is sharp against the coin's usual daily move and a close two days later below that fall day's close, the sharper that one-day fall was (in usual daily moves), the larger the coin's fall over the next twenty days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

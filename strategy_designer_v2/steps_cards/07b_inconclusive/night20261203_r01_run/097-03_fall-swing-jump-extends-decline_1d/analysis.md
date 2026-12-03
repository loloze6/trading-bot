---
line: 7.b inconclusive
backtest: 097-03_fall-swing-jump-extends-decline_1d
idea tested: 097-03_fall-swing-jump-extends-decline
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2346 USD
---
## Findings
- **F1:** The tested result points the way the idea predicts but is too thin to clear the bar: a mean short-direction 10-day excess return of +3.13 % with t 1.38 over 63 cases on 41 days; the idea's size is +2.18 % per case (t 1.75, 178 days), 0.118 of a usual move and 7.6 times the 0.29 % cost of a trade.
- **F2:** Too few coins carry the test: of the brief's 12 coins, only 6 ran in the explore half, and ADA only in one window (122 bars). BTC alone gives 47 of the 111 five-day cases, and CRV, GRT and ALGO have no data at all. Yet 19 coins have daily data across folds A to D (LTC, LINK, UNI, AAVE, AVAX, SOL, NEAR, SUI, TAO and ONDO besides the ones tested).
- **F3:** Where it shows, the effect is on the short side and comes from the fall itself. Rising agitated bars after a 3-day fall give +3.45 % short-direction excess over 5 days (t 1.90, 111 cases, 75 days) and +4.06 % over 10 days (t 0.97, 56 cases). Bars after a 3-day rise give −2.43 % (t −1.91, 153 cases), and all regime bars together give −0.18 % (t −0.15).
- **F4:** The effect is spread across most coins rather than resting on one. Over 5 days, ZEC gives +8.6 % (t 2.38, 14 cases), XRP +8.1 % (t 1.96), XMR +4.6 % (t 1.28) and BTC +2.4 % (t 1.36); only ETH goes against it, at −1.6 % (t −0.57, 21 cases). Per-coin counts of 14 to 47 cases are too small to judge any one coin.
- **F5:** The swing growth that the idea grades on does not grade the move. Over 5 days the swing-ratio terciles give +1.8 %, +1.2 % and +1.2 % (Spearman 0.0007), and over 10 days the Spearman is −0.15. Step 5's upper-minus-lower half check is −0.9 %, and fall depth does not grade either (Spearman −0.007 over 5 days, −0.11 over 10). The unclear verdict comes from too few cases, not from a measured grading.

## Ideas
- `097-03.b1_swing-jump-decline-more-coins` (from F1, F2, F3, F4): In a rising, agitated market, when a coin has fallen over the past 3 days, the more its 5-day swing has grown against its 20-day swing, the further the coin falls over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

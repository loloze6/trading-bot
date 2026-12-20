---
line: 7.b inconclusive
backtest: 133-01.c1.g2.b1_volume-breakout-more-coins_4h
idea tested: 133-01.c1.g2.b1_volume-breakout-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4166 USD
---
## Findings
- **F1:** The test's main measure is on the side the idea predicts but just short of the bar, with a mean 3-bar excess of +0.184 % and t 1.993 on 2,184 independent days. My own grid agrees: +0.38 %, t 2.18 on 1,081 days at 3 bars, while the 1-bar excess is −0.07 % (t −1.04), the 6-bar +0.29 % (t 1.26) and the 12-bar +0.50 % (t 1.59), so the plan's 12 hours is the horizon where it shows best.
- **F2:** The effect lives in the heavy-volume breakouts only, and the light ones pull the other way. By quintile of the bar's volume against the prior five days, the 3-bar excess runs −0.41 % (t −2.39), −0.08 %, −0.09 %, +0.45 % (t 1.99) and +1.81 % (t 2.58). This is the test's own heavier-minus-lighter difference, +0.55 % (Welch t 4.15). Because the test's forecast is always long, the lighter half's losses diluted the main measure.
- **F3:** The heavy-volume gradient is not one coin or one period, and it is not outliers. Without DOGE the top quintile is +1.13 % (t 3.38) and the bottom −0.43 % (t −2.45). In windows w1–w12 the top quintile is +1.36 % (t 2.56) and in w13–w18 it is +2.16 % (t 1.84). The top quintile's 1 %-winsorised mean is +1.26 %, with 55.9 % of cases above 0.
- **F4:** Volume and the depth of the close above the prior high add together. Breakouts both heavy (top two volume quintiles) and deep (top two depth quintiles) give +1.82 % over 3 bars (t 3.10, 393 days, 57.4 % above 0). Heavy but shallow gives +0.09 %, deep but light +0.18 %, and both low −0.17 %. The depth quintiles alone run from −0.08 % to +1.77 % (t 2.59).
- **F5:** The effect is not confined to one regime. In rising markets the top two volume quintiles give +1.07 % (t 3.07) and +3.37 % (t 1.88). Outside rising markets the top quintile still gives +0.94 % (t 2.25), and the bottom quintile is negative in both (−0.61 % and −0.29 %).
- **F6:** The average case is too small to pay, and the heavy, deep cases are not. The idea's total move per case is +0.21 %, 0.7 times the 0.31 % cost of a trade. The heavy-and-deep cases in F4 move about +1.8 % over 3 bars, roughly 6 times that cost.
- **F7:** More data is available than the backtest read. The backtest ran 12 coins, several of them in few windows (AAVE and GRT 2 windows, DOT 3). The data offers ETH, XMR, LINK, TRX, UNI, AVAX, SOL, NEAR, SUI, TAO and ONDO on 4h bars across folds A–D, and the test never read them.

## Ideas
- `133-01.c1.g2.b1.b1_volume-breakout-full-coin-set` (from F1, F3, F7): When a 4-hour bar closes above the highest high of the coin's previous 24 hours, the price keeps rising over the next 12 hours. The rise is larger the heavier the bar's volume is against the coin's bars of the previous five days.
- `133-01.c1.g2.b1.b2_heavy-deep-breakout-continuation` (from F2, F3, F4, F5, F6): When a 4-hour bar closes above the highest high of the coin's previous 24 hours, the price keeps rising over the next 12 hours only as the bar's volume runs heavier than the coin's bars of the previous five days, and the rise is larger the heavier that volume and the further the close sits above that high.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

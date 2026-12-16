---
line: 7.c no effect
backtest: 133-04.b2.b1_down-volume-share-more-coins_1d
idea tested: 133-04.b2.b1_down-volume-share-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4222 USD
---
## Findings
- **F1:** In the plan's own situation the coins rose instead of falling. The |forecast|-weighted 5-day excess fall was +0.11 % with t 0.13 over 202 days. The total move per case was a 1.36 % rise (366 cases), of which 0.65 % was above drift (t -1.04, 289 days). The short book lost, with a Sharpe of -1.86 and -22.4 bps a day in a position.
- **F2:** The gradient points the idea's way, but its strength sits in rises after a low down-volume share, not in falls after a high one. In rising calm with the 10-day return up, at 5 days, the lowest third of the share was followed by +4.08 % excess and the highest third by -0.45 % (Welch t -1.61, 118 cases, 81 days). At 1 day, the lowest fifth of the share was followed by +0.71 % (t 1.89), and the top two fifths by -0.47 % and -0.12 %.
- **F3:** The link between share and next move grows with the horizon. In rising calm with the 10-day return up, the Spearman correlation of the 10-day down-volume share with the excess return was:
- **F4:** Even at 10 days, a heavy down-volume share did not bring an absolute fall. After an above-median share, the excess move was -0.80 % but the total move was +1.42 %, rising in 54 % of cases. After a below-median share the total move was +8.87 %. A short gains only on the excess, not on the price, and still pays the 0.30 % cost per trade.
- **F5:** The 20-day down-volume share behaves like the 10-day one. Over the next 10 days in rising calm with the 10-day return up, its correlation with the excess move was -0.34 (52 cases). Its above-median excess was +0.53 % against +5.90 % below.
- **F6:** The 10-day correlation in rising calm was negative on most coins: BTC -0.15 (40 cases), XMR -0.11 (16), XRP -0.46 (11), TRX -0.14 (7), ZEC -0.02 (10). ADA was the exception at +0.43 (7). Outside rising calm, at 5 days with the 10-day return up, the correlation was only -0.04 (583 cases), so the gradient is specific to the regime.

## Ideas
- `133-04.b2.b1.c1_down-volume-share-ten-days` (from F3, F2, F4, F6): In a rising, calm market, when a coin's 10-day return is still up, the larger the share of that period's volume traded on its down days, the more its price falls over the next 10 days.
- `133-04.b2.b1.c2_20-day-down-volume-share-short` (from F5, F3, F4): In a rising, calm market, the larger the share of a coin's last 20 days of volume traded on its down days, the more its price falls over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

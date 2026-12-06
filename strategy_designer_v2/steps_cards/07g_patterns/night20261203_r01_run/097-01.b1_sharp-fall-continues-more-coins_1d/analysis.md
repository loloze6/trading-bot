---
line: 7.g patterns
backtest: 097-01.b1_sharp-fall-continues-more-coins_1d
idea tested: 097-01.b1_sharp-fall-continues-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4018 USD
---
## Findings
- **F1:** On the 10-day grid in rising agitated markets (135 non-overlapping cases on 5 coins), the coin's short-direction unusual move is -1.10 % per case with t -0.59. In this half of the data the regime as a whole carries no short edge; the coin tends to rise slightly more than its normal drift.
- **F2:** The strongest pattern in the regime runs against the short side. Coins in the top quartile of nearness to their 20-day high (within 1 % of it) rise 12.2 % beyond drift over the next 10 days (short-direction move -12.2 %, t -2.31, 29 cases). Coins in the top tercile of the scaled 3-day return rise 3.5 % beyond drift over 5 days (t -2.87, about 77 cases), and did so in both the early and the late windows (-2.2 % and -4.1 %).
- **F3:** After the sharpest scaled 3-day falls (bottom tercile), the coin falls only modestly further: +1.74 % short-direction over 5 days (t 1.20) and +1.87 % over 10 days (t 0.68). This matches step 5's +1.32 % (t 1.22, 251 days) and cannot be told from 0.
- **F4:** Across the whole regime, the grading by depth of fall is weak. Spearman's rho between the scaled 3-day return and the 5-day short-direction move is -0.146 (p 0.027, 231 cases), and between the 20-day drawdown and that move is -0.153 (p 0.020). At 10 days the r3s rho falls to -0.09 (p 0.34). F2 suggests the gradient comes mostly from the upper end, coins near their highs that keep rising, rather than from deep falls that keep falling. With about thirty angles examined, a p of 0.02 does not stand out.
- **F5:** The book's trades lose most where the forecast is mildest. The shallowest-fall tercile (mean entry forecast -6.1) loses 6.28 % per trade and lasts 17.8 days, against 3.33 % and 9.5 days for the deepest-fall tercile (forecast -18.6). Only XRP's 37 trades are positive (+6.95 %); ETH's 72 trades average -10.3 %.
- **F6:** The book's daily results mirror the coins' daily moves. Its worst decile of days (-5.35 %) falls on days when the coins rose 9.69 %, and its best decile (+5.56 %) on days when they fell 9.57 %. The book is a plain short of rising coins, with no timing edge that shows on its extreme days.
- **F7:** No other angle gives a short-side effect that stands out. These include the 20-day volatility top quartile (+4.6 %, t 1.26), the close position in the day's range (top quartile +3.9 %, t 1.06), the volume ratio, volume on down days, the short-term over long-term volatility ratio, the 50-day extension (sign flips between early and late windows), weekday, coin and window. All |t| < 2 on the short side or inconsistent across windows.

## Ideas
- No ideas: In rising agitated markets, no short-side pattern stands out from chance across the angles examined. The only effect that clears the bar is that coins near their 20-day high or after a strong 3-day rise keep rising (F2), which is a long effect outside this research's short-only box. The brief's sharp-fall continuation remains weak and ungraded (F3, F4), well below a size worth trading.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

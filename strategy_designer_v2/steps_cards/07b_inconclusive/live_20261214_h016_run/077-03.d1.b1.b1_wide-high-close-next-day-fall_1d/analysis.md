---
line: 7.b inconclusive
backtest: 077-03.d1.b1.b1_wide-high-close-next-day-fall_1d
idea tested: 077-03.d1.b1.b1_wide-high-close-next-day-fall
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4193 USD
---
## Findings
- **F1:** The tested effect points the way the idea predicts but is small: over the next day the short's unusual move is +0.43 % (t 1.51, 370 case-days, 513 cases). In my reconstruction of the cases it is +0.85 % (t 1.52, 142 days, 175 cases), with a median of +0.55 %, 56 % of cases positive, and +0.72 % with the top and bottom 2 % of cases clipped. So the result is not driven by a few outliers. It is short of the bar only through noise, at 0.082 of a usual 5.2 % daily move.
- **F2:** The effect points the predicted way across the data, never strongly in any one part. Every explore year is positive, between +0.48 % and +1.24 % (2017 to 2021, 16 to 63 cases each, every t ≤ 1.22). Eight of nine windows are positive; w15 is the exception at −0.43 % on 36 cases. Five of six coins are positive (LTC +1.02 % on 52 cases, ZEC +1.22 % on 56, BTC +0.33 % on 31, ETH +0.37 % on 25); DOGE is the exception at −2.86 % on 6 cases. No subset of coins, periods or regimes holds it alone.
- **F3:** The move appears only over the next day and is spent after it, as the brief says. Over 2, 3 and 5 days the cases' short unusual move is −0.02 % (t −0.02), −0.59 % (t −0.62) and −0.35 % (t −0.31). The plan's 1-day horizon is the right one.
- **F4:** Across all choppy-agitated days the close-position signal is graded end to end. The short's next-day move runs from −1.09 % in the lowest-close quintile (t −2.22, 91 days) to +0.81 % in the highest (t 1.52, 96 days), with a Spearman correlation of 0.107 over 555 bars. The lower-close side, which this short-only box cannot trade, is the clearer one.
- **F5:** Grading by the day's width, one of the idea's claims, is absent. By range tercile the cases' next-day short move is +0.92 %, +0.58 % and +1.07 % (about 58 cases each). Across all regime bars the range quintiles are all near zero or negative (−0.19 % to −0.82 %, every |t| < 1). So no narrower, width-conditioned idea would sharpen the answer.
- **F6:** The test ran on few coins and few regime days, so the result is limited by its sample. The explore record holds only 7 coins (BTC, ETH, LTC, ZEC, DOGE, ATOM, ALGO) and 555 choppy-agitated bars. Step 6 found regime days are 6 % of the coins' days. Many coins in the available data were never run: XMR, XRP, ADA, LINK, TRX, UNI, SOL, NEAR, SUI, TAO and ONDO.

## Ideas
- `077-03.d1.b1.b1.b1_wide-high-close-fade-more-coins` (from F1, F2, F3, F6): In a choppy, agitated market, a day that closes near its high on a range wide against the coin's 30-day swing is followed by a fall over the next day. The fall is larger the wider the day against that swing and the nearer the close sits to the high.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

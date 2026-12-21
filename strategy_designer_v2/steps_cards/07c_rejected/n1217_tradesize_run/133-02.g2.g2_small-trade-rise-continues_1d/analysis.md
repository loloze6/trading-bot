---
line: 7.c no effect
backtest: 133-02.g2.g2_small-trade-rise-continues_1d
idea tested: 133-02.g2.g2_small-trade-rise-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5919 USD
---
## Findings
- **F1:** The tested bet shows no edge, and its grading runs backwards. Per case the unusual move was +0.20 % (t 0.31, 1034 days). The slope on forecast size was −0.0021. By plan-forecast quartile the 10-day excess was +0.2 %, +6.9 %, +14.3 % and +4.3 % (t 0.04 to 1.45). On the raw trade-size ratio, the deepest-below-norm rises (q0, −30 %) earned +8.6 % against +11.2 % for the milder q1 (−10 %), so a smaller trade size did not bring a larger rise.
- **F2:** Instead of reversing, moves made on below-norm trade size continued on both sides. Rises on small trades were +8.4 % over 10 days (t 1.81, 54 days). Falls on small trades kept falling at every horizon: −0.5 % over 1 day (t −2.23), −1.6 % over 3 (t −2.23), −3.0 % over 5 (t −2.41) and −5.0 % over 10 (t −2.14, 74 days).
- **F3:** Continuation in the move's direction was concentrated in below-norm trade size, the opposite of the brief, which expected continuation on large trades. Over 5 days the bottom two trade-size quintiles continued +2.3 % (t 2.01) and +6.9 % (t 2.83), while the top two gave −0.3 % and +0.4 % (t −0.36, 0.42). The Spearman correlation of trade-size ratio with signed continuation was −0.105 at 5 days and −0.103 at 10.
- **F4:** A jump in the 3-day trade count above its 30-day norm also preceded continuation, not reversal. Over 10 days the signed continuation was −1.9 %, +2.0 %, −1.3 %, +7.3 % (t 2.17) and +11.3 % (t 2.87) from the lowest to the highest trade-count quintile, with an overall Spearman of 0.138. It held on both sides: up +11.1 % (t 2.34, 56 days) and down +6.6 % (t 2.56, 48 days). Inside the top two quintiles it was not graded further (Spearman 0.012).
- **F5:** The effect lives in rising markets. For high-trade-count moves, signed 10-day continuation was +18.3 % (t 3.16) in rising, +3.5 % (t 1.64) in choppy and +1.5 % (t 0.48) in falling. For small-trade moves it was +12.3 % (t 2.57) in rising against +1.7 % and +2.0 % in choppy and falling. Small-trade rises alone gave +16.4 % (45 cases) in rising against −3.6 % in choppy and +0.5 % in falling.
- **F6:** The excess is uneven over time and coins, so it is fragile. By year, high-trade-count continuation was +41 % in 2017 and +13.5 % in 2021, but only +0.3 % to +2.9 % in 2018 to 2020. By coin it was largest on DOGE (+28.7 %) and XRP (+14.9 %) and small on BCH (+2.9 %) and FIL (+1.5 %).

## Ideas
- `133-02.g2.g2.c1_trade-count-burst-moves-continue` (from F4, F6): A coin's three-day move made while its number of trades over those three days jumps above its own 30-day norm continues in the same direction over the next 10 days, and the larger the jump in trade count, the larger the further move.
- `133-02.g2.g2.c2_trade-burst-continuation-rising` (from F4, F5): In a rising market, a coin's three-day move made while its number of trades over those three days jumps above its own 30-day norm continues in the same direction over the next 10 days, and the larger the jump in trade count, the larger the further move.
- `133-02.g2.g2.c3_small-trade-moves-keep-going` (from F2, F3): A coin's three-day move made while its average trade size over those three days is below its own 30-day norm continues in the same direction over the next 5 days, and the further the trade size is below its norm, the larger the further move.
- `133-02.g2.g2.c4_small-trade-rise-in-uptrends` (from F1, F5): A coin's three-day rise made while its average trade size over those three days is below its own 30-day norm keeps rising over the next 10 days, the further the trade size falls below its norm the larger the further rise, only while the coin is in a rising market.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

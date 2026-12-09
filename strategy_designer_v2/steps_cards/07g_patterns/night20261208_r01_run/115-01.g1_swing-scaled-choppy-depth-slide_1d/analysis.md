---
line: 7.g patterns
backtest: 115-01.g1_swing-scaled-choppy-depth-slide_1d
idea tested: 115-01.g1_swing-scaled-choppy-depth-slide
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4933 USD
---
## Findings
- **F1:** Choppy bars on a 10-day grid, with the forecast's depth measure (close below its 30-day high, in 30-day swing units) split into fifths over all bars, fall more than the coin's drift only at the deep end: deepest fifth -8.17 % (t -2.83, 47 cases on 26 days), second fifth -6.04 % (t -3.10, 34 cases on 23 days), the other three fifths +0.16 % (t 0.08, 104 cases on 52 days).
- **F2:** The deep choppy fall is broad, not one coin or one stretch: the two deepest fifths are negative on all 10 coins with cases (from -0.2 % on GRT, 2 cases, to -12.1 % on TRX, 2 cases; BTC -5.7 % on 12 cases, LTC -5.1 % on 18, ZEC -10.7 % on 13), and in both halves of the explore windows (w1-9 -4.0 % on 20 cases, w10-18 -8.3 % on 61).
- **F3:** The same depth in a falling market carries no fall: deepest fifth -1.40 % (t -0.40, 88 cases on 29 days), second fifth -1.54 % (t -0.56), which matches the brief's third claim.
- **F4:** Inside choppy, the deep-end fall is clearest when the market is calm: deepest fifth -8.9 % (t -3.04, 14 cases) and second fifth -9.4 % (t -2.91, 11 cases). Under agitation it is weaker: -5.1 % (t -1.16, 14 cases) and -4.2 % (t -2.20, 17 cases). Choppy calm as a whole runs -3.3 % against drift (t -2.31, 75 cases), choppy agitated -0.5 % (t -0.26, 68 cases).
- **F5:** The book lost because it shorted the middle depths, not the deep end. Over all choppy bars, its position gain a day was +13.5 bps in the deepest depth fifth (99.7 % short, mean forecast -16.2), but -10.3 bps in the second fifth (98 % short, forecast -8.8) and -7.2 bps in the third (81 % short, forecast -4.2), where the next day's raw return was +35 and +23 bps.
- **F6:** The effect builds over about 10 days. In the deepest fifth it is -1.42 % over 3 days (t -0.79) and -1.32 % over 5 days (t -0.40), against -8.17 % over 10 days (t -2.83). Over 20 days it is -6.3 % (t -0.97, 17 cases), unresolved.
- **F7:** A caution against F1: on every choppy bar, not only the grid, the deepest fifth's next-day raw return is +11.3 bps. So the 10-day grid fall rests on few independent days (26), and the full-data verdict's weighted t was 1.50.
- **F8:** Two other patterns are already held by mapped strategies. In a rising market, the deepest fifth falls -7.2 % (t -2.57, 18 days); this is the short leg of 034-01 "rising nearness to high rises", whose side is both. In choppy markets, a large one-day fall is followed by +2.76 % over 3 days (t 3.09, 153 cases); this sits close to the choppy wide-low-close rebound strategies (077-01, 103-02.g1.d1.b1.g2).

## Ideas
- `115-01.g1.g1_calm-chop-deep-break-slides` (from F1, F2, F3, F4, F5): In a choppy, calm market, the further a coin's close sits below its highest close of the past 30 days, measured in units of its typical daily swing over those 30 days, the larger its fall over the next 10 days, and the fall is concentrated among the deepest closes.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

---
line: 7.b inconclusive
backtest: 126-01_calm-uptrend-heavy-up-day-continues_1d
idea tested: 126-01_calm-uptrend-heavy-up-day-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4041 USD
---
## Findings
- **F1:** The positive main result rests on one window. In w4 (2017, ETH) the 5 forecast cases averaged +36.8 % excess over 5 days. Without w4, the forecast cases average +0.42 % (t 0.30, 121 cases on 101 days), against +1.86 % (t 1.18, 126 cases on 106 days) with it.
- **F2:** The heavy-volume rising-calm up days (volume above the 30-day mean) average +1.16 % excess over 5 days (t 0.70, 96 cases on 80 days). Without w4 they average -0.80 % (t -0.63, 91 cases). Without ETH they average -1.19 % (t -0.71, 56 cases). Their median is -2.0 % in every cut.
- **F3:** The effect is not graded by volume. Up days binned by volume ratio give 5-day excess returns of -1.3 % (≤0.7), +2.3 % (0.7–1.0), -2.2 % (1.0–1.3), +4.9 % (1.3–1.7), +8.8 % (1.7–2.5) and -4.2 % (>2.5). The rank correlation of volume ratio with excess is 0.07 without w4, and step 5's upper-minus-lower half difference was -0.41 %.
- **F4:** The heavy-volume effect is spread unevenly across coins, and most coins with heavy cases lose. ETH averages +4.4 % (40 cases) and ZEC +4.4 % (14 cases). BCH (-4.6 %, 5), LTC (-1.2 %, 10), XMR (-2.2 %, 17), TRX (-5.0 %, 7) and the single ALGO, ATOM and DOGE cases are all negative.
- **F5:** The tested coins give few cases, because only 11 % of their days are rising calm and 581 active bars fed 286 cases. The rising-calm days on these coins already drift +1.20 % in excess over 5 days (t 1.03, 236 cases), which is about the same as the heavy-volume subset. Many more coins with daily data in folds A to D are available but were not used: BTC, XRP, ADA, LINK, SOL, AVAX, UNI, NEAR, INJ, SUI, TAO, ONDO.

## Ideas
- `126-01.b1_calm-uptrend-volume-burst` (from F1, F2, F5): In a rising, calm market, an up day traded on volume above the coin's own 30-day average is followed by a rise over the next 5 days, and the heavier that day's volume against the average, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

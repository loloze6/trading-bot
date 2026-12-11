---
line: 7.g patterns
backtest: 098-02.g1.g1.g1.b1_thin-volume-rise-day-fade_1d
idea tested: 098-02.g1.g1.g1.b1_thin-volume-rise-day-fade
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4278 USD
---
## Findings
- **F1:** In rising calm days on the 2-day grid, the short-direction 2-day excess return is graded by the day's volume against its prior 20-day mean, not by the day's rise. The thinnest volume quintile (ratio 0.15 to 0.52) gives +2.03 % (132 cases, 90 days, t by day 2.78). The heaviest quintile (ratio 1.56 to 5.38) gives -1.62 % (131 cases, 97 days, t -2.30). The slope on log volume ratio is -0.0164 (corr -0.14, n 656). Across the five quintiles of the day's rise scaled by its 60-day swing, the excess is flat and not ordered (-0.68 %, +0.13 %, -0.75 %, +0.86 %, +0.35 %, every t under 1.5). The tested idea sized its short by the scaled rise, which carries none of the gradient.
- **F2:** The thin-volume give-back does not need a rise day. Thinnest-quintile up days give +1.82 % (72 cases, 55 days, t 2.12), and thinnest-quintile down days give +2.29 % (60 cases, 38 days, t 1.84).
- **F3:** The thin-volume give-back is strongest on days closing in the upper half of their range: +1.83 % (81 cases, 64 days, t 2.53). The same thin quintile on low closes gives +2.36 % but with t 1.66. Across all rising calm days, the top two close-location quintiles give +1.68 % (t 2.82) and +0.96 %, while the bottom three are all negative (-0.52 %, -0.66 %, -1.10 %).
- **F4:** The thin-volume give-back lives in rising calm only. Outside rising calm, the thinnest volume quintile gives +0.40 % (641 cases, 348 days, t 1.07), against +2.03 % (t 2.78) inside.
- **F5:** The thin-volume give-back is spread over both days and fades by five days. In the thinnest quintile, the raw return is -0.60 % on day 1 and -0.86 % on day 2 (2-day -1.45 %). The 5-day excess on its own grid falls to +1.23 % (t 1.13).
- **F6:** The thin-volume give-back holds across coins, not on BTC. The thinnest quintile's 2-day excess is positive on 7 of 8 coins (ETH +2.40 % t 2.36, XRP +3.88 % t 2.71, ADA +5.21 % t 3.63, TRX +5.77 % t 2.59), and BTC is the exception at -0.69 % (32 cases, t -1.10). By year it is positive in 2017 to 2021 and strongest in 2021 (+3.97 %, t 2.52).
- **F7:** The book lost money because it held positions past the 2-day horizon.

## Ideas
- `098-02.g1.g1.g1.b1.g1_thin-volume-high-close-fade` (from F1, F3, F4, F5): In a rising, calm market, a day that closes in the upper part of its range on volume light against the coin's average volume of the past 20 days is followed by a fall over the next two days, and the fall is larger the lighter that day's volume is against its average.
- `098-02.g1.g1.g1.b1.g2_calm-uptrend-thin-volume-fade` (from F1, F2, F4, F6): In a rising, calm market, a day traded on volume light against the coin's average volume of the past 20 days, whichever way it moved, is followed by a fall over the next two days, larger the lighter the volume.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

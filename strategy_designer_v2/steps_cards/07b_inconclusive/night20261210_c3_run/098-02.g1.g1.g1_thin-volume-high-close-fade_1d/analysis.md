---
line: 7.b inconclusive
backtest: 098-02.g1.g1.g1_thin-volume-high-close-fade_1d
idea tested: 098-02.g1.g1.g1_thin-volume-high-close-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4003 USD
---
## Findings
- **F1:** The test's result is on the side the idea predicts but fails its own gradient. The main measure is a mean short-side unusual 2-day move of +0.76 % with t 2.45 over 376 case-days, but the larger-forecast half earns 0.16 points less than the smaller half (−0.00155), so the grading the idea claims is absent.
- **F2:** In the explore half, volume lightness does not grade the move. Over 2 days the unusual move is +1.53 % (t 2.04) for the thinnest-volume third, −0.47 % (t −0.75) for the middle third and +1.74 % (t 2.34) for the third nearest average volume, and its Spearman correlation with the unusual move is only 0.029.
- **F3:** Closeness to the day's high does not grade the move either. The lowest-close third earns +0.08 % (t 0.12), the middle third +2.09 % (t 2.50) and the highest-close third +1.33 % (t 1.78), with a Spearman correlation of 0.061.
- **F4:** What does grade the move is the signal day's own return. Cases whose day rose most (top third) give back +2.81 % unusual over 2 days (t 2.90, 87 cases, 64 days), against +0.34 % (t 0.67) after down days and +0.35 % (t 0.52) after flat days. The day's return has the strongest Spearman correlation with the unusual move: 0.163, against 0.061 for the close's position and 0.029 for volume.
- **F5:** The give-back needs the thin-volume, high-close setting. Across all rising-calm days, up days alone give back nothing: +0.14 % over 2 days, t 0.31, 334 cases. Up days ranked by their rise against the 20-day swing are not monotone either: −1.62 %, +1.73 % and +0.32 % by third.
- **F6:** The effect is short-lived and mostly unusual move, not total move. The unusual move's t is 2.50 at 1 day, 2.28 at 2 days, 1.84 at 3 days and 1.56 at 5 days, while the total move stays small (+0.56 % at 2 days, t 1.10) because the coins drift up in this regime.
- **F7:** The effect is spread across coins but absent on BTC. ADA (+3.81 %, 13 days), ETH (+1.70 %, 77 days), XRP (+1.87 %) and BCH (+2.59 %) are positive, while BTC, the largest share of cases (86 days), is at +0.04 % (t 0.09).

## Ideas
- `098-02.g1.g1.g1.b1_thin-volume-rise-day-fade` (from F1, F4, F5, F2, F3): In a rising, calm market, a day that rises and closes in the upper part of its range on volume light against the coin's average volume of the past 20 days is followed by a fall over the next two days. The fall is larger the larger that day's rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

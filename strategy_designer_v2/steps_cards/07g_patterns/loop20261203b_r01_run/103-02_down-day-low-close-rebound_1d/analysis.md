---
line: 7.g patterns
backtest: 103-02_down-day-low-close-rebound_1d
idea tested: 103-02_down-day-low-close-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4240 USD
---
## Findings
- **F1:** In choppy agitated markets, down days split into fifths by the fall's size against the coin's own 30-day daily swing. Only the deepest fifth (mean z −1.89) is followed by a strong next day: +3.54 % above the coin's normal drift (t 2.46, 65 cases on 48 days). The middle fifths give −0.23 % and +0.03 % (t −0.25 and 0.03). So the rebound sits in the deepest falls, not spread evenly with size.
- **F2:** All regime days split into sixths by scaled return give the same picture. The lowest sixth (mean z −1.43) gains +2.50 % the next day (t 2.74, 116 cases on 88 days), while the other five sixths range from −0.75 % to +0.82 % with no t above 1.4.
- **F3:** The deep-fall rebound runs past one day. On non-overlapping grids, the deepest fifth gains +5.64 % over 2 days (t 1.96), +2.93 % over 3 days (t 2.08) and +6.27 % over 5 days (t 1.93). With the deepest third of down days taken on all bars, it gains +3.86 % over 3 days (t 2.96, 105 cases on 79 days), against +0.40 % (t 0.30) and −0.43 % (t −0.45) for the other two thirds.
- **F4:** The deep-fall effect is specific to the regime. Outside choppy agitated markets, the deepest fifth of scaled down days gains only +0.60 % the next day (t 1.46, 585 cases on 253 days), against +3.54 % inside.
- **F5:** The tested grading by close location is weak and not monotone. Down-day quartiles from close-near-high to close-near-low give +0.67 %, +0.24 %, +1.76 % and +1.39 % the next day (t 0.65, 0.28, 2.07, 2.01). Among the two deepest fifths of falls, the lower-close half does no better than the other half: +1.69 % (t 2.08) against +2.89 % (t 1.96) next day.
- **F6:** The deep-fall rebound holds across coins and in the two years with enough cases, though not in a sparse early year. Over 3 days it is positive on every coin with enough cases: XMR +4.62 % (t 2.93), ZEC +6.08 % (t 2.54), XRP +5.39 % (t 2.06), BTC +4.11 % (t 1.64), LTC +1.92 % (t 0.68). By year it is +2.79 % in 2020 and +5.39 % in 2021 next day, but −0.39 % in 2017 on 6 cases.
- **F7:** The book is not sized for this. Its mean position is 0.59 on the deepest two fifths of falls and 0.34 to 0.44 on the shallow ones, so it holds a large position on down days that earn about nothing. The book's Sharpe is 0.63, under holding's by 0.46.
- **F8:** Caution on the shallowest fifth of down days (mean z −0.09). It also gains +1.77 % the next day (t 2.64), which gives a U-shape. With about 15 angles read (fall size, location, 3- and 10-day runs, range, volume, gap, weekday, year, coin), only the deep-fall rebound recurs across horizons, coins and the regime contrast; the Tuesday result (+2.23 %, t 2.86) and the gap-down fifth (+1.62 %, t 1.91) are treated as chance.

## Ideas
- `103-02.g1_deep-scaled-fall-three-day-rebound` (from F1, F2, F3, F4, F6): In a choppy, agitated market, the larger a coin's one-day fall measured against its own usual daily swing over the past month, the larger its rise over the next three days.
- `103-02.g2_scaled-fall-depth-next-day-rebound` (from F1, F2, F4, F5, F7): In a choppy, agitated market, the further a coin's one-day fall goes beyond its own usual daily swing over the past month, the larger its rise the next day, whatever where the day closes in its range.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

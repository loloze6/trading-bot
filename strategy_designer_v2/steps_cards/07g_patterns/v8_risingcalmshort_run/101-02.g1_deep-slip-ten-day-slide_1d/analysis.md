---
line: 7.g patterns
backtest: 101-02.g1_deep-slip-ten-day-slide_1d
idea tested: 101-02.g1_deep-slip-ten-day-slide
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4173 USD
---
## Findings
- **F1:** Inside rising calm, on the 10-day grid, the slip below the 20-day closing high in 30-day usual daily moves ranks with the next 10 days' return above the coin's drift (Spearman 0.31, p 0.006, 77 cases; OLS t 2.57). On every rising-calm bar, overlapping, the same ranking holds (Spearman 0.28, 724 bars). The deep, mid and shallow terciles go -3.6 %, +2.2 % and +6.1 %, so the idea's direction is in the bars.
- **F2:** Most of the spread comes from the shallow side. On the grid, shallow slips are followed by +9.3 % above drift over 10 days, while deep and mid slips are followed by only -2.0 % and -1.8 %. Yet the book stays short on shallow slips (mean allocation -0.78 against -1.05 on deep ones), and it loses there: -0.24 % per bar, summed -0.63, against -0.40 on the deep tercile. The loss is carried by shorting coins that sit near their high.
- **F3:** The relation is clearest at 5 days. It is absent at 3 days (Spearman 0.04, p 0.53, 262 cases). At 5 days it is Spearman 0.27, p 0.0006, 159 cases, with deep -1.9 %, mid +1.0 % and shallow +4.1 % above drift. At 20 days it is Spearman 0.38, p 0.03, but on only 34 cases.
- **F4:** The slip measured from a 40-day closing high predicts as well as the 20-day one (Spearman 0.30, p 0.010, OLS t 2.55, 72 cases). The 10-day high predicts less (Spearman 0.27, t 1.95) and the 60-day high also less (Spearman 0.29, t 1.84). The number of days since the high does not predict at all (Spearman -0.10, p 0.36).
- **F5:** The deep-slip fall is not stable across windows. Deep-tercile cases gained +5.1 % above drift in w1–w12 (6 cases) and lost -4.1 % in w13–w18 (20 cases). By coin, the deep tercile is negative on ADA, BTC, TRX, XMR and XRP, and positive on ZEC (+10.0 %, 4 cases).
- **F6:** Weekdays in rising calm show a Monday next-day return of -0.90 % (t -2.2, 149 bars) and a Friday one of +1.41 % (t 3.3, 148 bars). I looked at about 20 angles, so the Monday short side does not stand out enough to count as a finding, and the Friday pattern is long, outside this research's side.

## Ideas
- `101-02.g1.g1_deep-slip-five-day-slide` (from F1, F3, F2): In a rising, calm market, the further a coin's close has slipped below its highest close of the past 20 days, measured in its 30-day usual daily moves, the larger its fall over the next 5 days from that close.
- `101-02.g1.g2_forty-day-high-slip-slide` (from F1, F4, F2): In a rising, calm market, the further a coin's close has slipped below its highest close of the past 40 days, measured in its 30-day usual daily moves, the larger its fall over the next 10 days from that close.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

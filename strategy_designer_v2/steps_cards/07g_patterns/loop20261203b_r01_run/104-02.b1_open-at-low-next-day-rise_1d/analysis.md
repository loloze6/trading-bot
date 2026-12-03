---
line: 7.g patterns
backtest: 104-02.b1_open-at-low-next-day-rise_1d
idea tested: 104-02.b1_open-at-low-next-day-rise
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6656 USD
---
## Findings
- **F1:** In choppy agitated markets the next-day gain follows down days, not up days. Next-day excess return over the coin's mean is +1.015 % after down days (364 bars) and −0.109 % on the up days where the book held a position (410 bars). So the book was long on the wrong half of the regime's days.
- **F2:** The tested shape is real but tiny on up days. The open's share of the range has a slope of −3.9 % on the next-day excess return (clustered t −2.15, 404 cases, 274 days). The same slope is +0.7 % at 2 days (t 0.18) and −2.6 % at 3 days (t −0.58), so the effect lasts one day only.
- **F3:** The no-dip signal is not separate from where the day closes. On up days, open share and close location share the next-day effect (t −1.88 and −1.98 together). Close location alone is as strong (t −2.19). The idea's measured size is −0.11 % per case (t −0.42, 423 days) against a trade cost of 0.27 %.
- **F4:** Measuring the dip against the coin's volatility instead of the day's range gives the same one-day picture. On up days the slope is −2.7 % (t −2.19, 390 cases, 265 days, range held fixed), then t −0.59 at 2 days and −0.86 at 3 days.
- **F5:** Across all regime days, a wide day relative to the coin's volatility is followed by a higher next day. The widest range quintile gains +1.43 % against +0.33 % for the narrowest (clustered t 2.06 with close and return held fixed). By year the effect points both ways (2017 t −1.91, 2021 t +2.52).
- **F6:** A large down day relative to volatility is followed by a rebound. The bottom quintile of down days gains +4.15 % next day and +5.90 % over 2 days (2-day clustered t −3.21, 164 cases, 119 days). With range and close location held fixed, its own t falls to −1.05. It is mainly 2020 and 2021 (t −3.09, −2.66), and 2017 points the other way.
- **F7:** Tuesday's next-day excess of +2.24 % (t 3.46, 108 cases) changes sign by year (2018 −1.48 %). It is one of many angles looked at and is not counted.

## Ideas
- No ideas: the brief's no-dip up-day effect lasts one day, cannot be told from the close location (F2, F3, F4), and its size of −0.11 % per case is far under the 0.27 % trade cost. The patterns that stand out in this regime are rebounds after wide or low-closing or sharp-falling days (F1, F5, F6). The regime map already holds these in choppy agitated long (076-02.b1 wide day low close rebound, 077-01.b1 width graded rebound, 077-03.d1 low close rebound), and the weekday, volume, 5- and 20-day return angles showed nothing beyond chance.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

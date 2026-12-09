---
line: 7.g patterns
backtest: 114-02.g1.b1_sharp-fall-rebound-more-coins_1d
idea tested: 114-02.g1.b1_sharp-fall-rebound-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4345 USD
---
## Findings
- **F1:** Volume best predicts the next day here. Days in the top fifth of volume, measured against the coin's 28-day median volume, were followed by a next-day excess return of +63 bps (t 2.50, 604 days, 1016 bars). The other four fifths were all slightly negative, from -16 to -21 bps, with t between -0.83 and -1.04.
- **F2:** The volume effect is strongest on falls. On days that fell more than one 20-day swing (z < -1), the top volume fifth was followed by +145 bps the next day (t 2.81, 146 days, 254 bars). The middle fifths gave only +39 to +92 bps (t 0.71 to 1.20). This +145 bps move is about 4 times the 0.34 % cost of a trade, while the tested idea's total move is +0.35 % (1.0 times the cost).
- **F3:** The rebound after a fall of 1 to 2 swings is not special to the rising agitated regime. Its next-day t is 2.38 in rising agitated (+159 bps), 2.09 in choppy agitated (+241 bps) and 1.92 in falling agitated (+190 bps). Pooled over all regimes it is +67 bps with t 1.78 (250 days). Agitated-market rebound ideas are already held on the map in falling agitated and choppy agitated.
- **F4:** The book's gain inside rising agitated comes from moderate falls (z between -2 and -1): +103 bps a bar, t 3.45, 85 days. Bars with smaller falls (z between -1 and -0.3) gave +10 bps (t 1.10). The book's top decile of days came after an average coin fall of -851 bps the day before.
- **F5:** The brief's turn of the month shows a weak price lean and contradicts the brief on volume.
- **F6:** No other angle stood out given how many cells were read: no weekday or regime-by-weekday pattern, nothing at the 3-day horizon after 1-, 5- or 20-day moves, and nothing by volatility level. Most t-values were within ±2, and the few beyond it were isolated cells out of about 200 read.

## Ideas
- No ideas: every idea is a discovery

## Discoveries (off the brief's theme: each becomes a brief, `discoveries/`)
- `114-02.g1.b1.g1_heavy-volume-fall-rebounds` (from F1, F2, F4): The heavier a coin's volume on a day it falls, relative to its usual volume over the past four weeks, the more its price rises over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

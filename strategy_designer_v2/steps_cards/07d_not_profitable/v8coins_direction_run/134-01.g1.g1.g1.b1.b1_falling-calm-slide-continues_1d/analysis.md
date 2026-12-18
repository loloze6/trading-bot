---
line: 7.d confirmed, not profitable
backtest: 134-01.g1.g1.g1.b1.b1_falling-calm-slide-continues_1d
idea tested: 134-01.g1.g1.g1.b1.b1_falling-calm-slide-continues
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.8081 USD
---
## Findings
- **F1:** The Calmar fails because the book's falls are one-day rallies against two shorts held together: the three worst book days (-5.5 %, -5.0 %, -3.9 %) came when LTC and XMR were both short (positions -0.16 to -0.69 of the book) and rose 7.6 % to 11.6 % in a day; the deepest fall (-7.7 %, w9) went from peak to trough in 2 days, against w8 -5.5 % and w12 -6.1 %; 36 % of the entries saw the coin rise more than 5 % during the hold; the chained book gained only +36 % over 676 book days.
- **F2:** The gain rests on few cases: 28 trades from 14 entries, all in 2018 and 2019 (w8, w9, w12) and all on LTC, XMR or XRP; the mean trade earned +4.05 % after fees but the median only +0.36 %; the book is in a position on 12 % of the regime's days.
- **F3:** The effect sits in the tested situation and not in the regime: a sharp fall followed by a slide earned a mean unusual short move of +11.6 % over 10 days (t 3.72, 15 independent cases); a sharp fall followed by a bounce earned +0.3 % (t 0.23, 18 cases); a slide of at least 0.75 usual moves with no sharp fall earned +3.1 % (t 2.08, 85 cases); every regime bar earned +2.5 % (t 2.18, 115 cases), so the regime alone gives about a fifth of the signal's move.
- **F4:** The forecast grades on the wrong quantity: the slide's depth barely sorts the outcome (by third: +8.9 %, +20.8 %, +5.1 %; correlation with the entries' gain 0.05), while the fall day's sharpness does (sharp-fall-and-slide cases: deepest-fall third +18.8 % against +3.9 % and +11.9 %; all sharp falls: deepest third +10.4 % against +2.2 % and +5.7 %; correlation of the fall's depth with the entries' gain -0.67, deeper is better).
- **F5:** The signal cases on the coins swinging most over the past 20 days earned least and carried the losing case: by 20-day daily swing, +15.8 %, +13.2 % and +5.8 % (the only case below -2 % sits in the highest third); among the book's entries the highest-swing third earned +1.6 % against +23.2 % in the middle third (correlation -0.29); the same swing grouping was not measured on regime bars without the signal.
- **F6:** Signal cases whose latest day had already turned up earned less: the highest third of the last day's move earned +7.1 % against +12.3 % and +15.3 %; among the book's entries, +3.6 % against +12.2 % and +13.4 %; this is the brief's own "no bounce" condition read on the last day (a bounce after the sharp fall, measured separately, earned +0.3 %, F3).

## Ideas
- `134-01.g1.g1.g1.b1.b1.d1_sharpest-unrecovered-fall-continues` (from F3, F4, F1, F2): In a falling calm market, after a one-day fall that is sharp against the coin's usual daily move and that the coin has not recovered two days later, the sharper that fall was (in usual daily moves), the larger the coin's fall over the next ten days.
- `134-01.g1.g1.g1.b1.b1.d2_slide-still-running-continues` (from F6, F3, F1): In a falling calm market, after a one-day fall that is sharp against the coin's usual daily move, the further the coin's close two days later sits below the fall day's close (in usual daily moves) and the lower its latest day closed, the larger its fall over the next ten days.
- `134-01.g1.g1.g1.b1.b1.d3_quiet-coin-slide-continues` (from F5, F3, F1): In a falling calm market, after a one-day fall that is sharp against the coin's usual daily move, the further the coin's close two days later sits below the fall day's close (in usual daily moves), the larger its fall over the next ten days, and larger the quieter the coin's daily moves over the past twenty days had been.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

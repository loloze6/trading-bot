---
line: 7.g patterns
backtest: 133-02.c1.g1_choppy-broad-rise-gives-back_1d
idea tested: 133-02.c1.g1_choppy-broad-rise-gives-back
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4105 USD
---
## Findings
- **F1:** Across all regimes, a coin up over 3 days while more than 70 % of the other coins rose did not give back over the next 5 days. Its excess over its drift was +1.2 % (t 0.46, 248 cases on 53 days). In the choppy regime the same situation gave -4.6 % (t -1.87, 79 cases on 32 days), which cannot be told from chance after many cuts. This agrees with the verdict's -0.02 % (t -0.03, 401 days).
- **F2:** Split by agitation, broad rises (coin up, more than 75 % of others up) pointed opposite ways. In a calm market they were followed by -6.3 % over 5 days (t -1.96, 45 cases on 14 days; Spearman of share against excess -0.23 on 97 coin-up cases). In an agitated market they were followed by +7.4 % (t 1.31, 87 cases on 28 days).
- **F3:** The calm give-back rests on one year and on few coins. In 2021 it was -7.7 % (t -2.61, 11 days) and in 2020 +2.4 % (t 1.20, 11 days). DOGE alone gave -15.3 % on 9 cases, while BCH, LTC and XMR were each within t -1.4 to -0.2.
- **F4:** The coin's 3-day move against the other coins' mean move carried no graded information over the next 5 days. The Spearman correlation was 0.054 on 617 cases. Quintile excesses were -3.4 % (t -1.98), +2.7 %, -0.8 %, -0.9 % and +2.4 % (t 0.69), with no monotone order.
- **F5:** The other coins' 3-day mean move did not order the next 5 days either. The Spearman correlation was -0.023 and the quintile excesses ran from -2.4 % to +2.0 %, all with |t| under 1.4.
- **F6:** Broad falls (coin down, most others down) were not followed by a rebound. The excess was -2.3 % (t -0.97) in agitated markets and -1.7 % (t -1.42) in calm ones. Broad moves in either direction show no reversal in this data.
- **F7:** The book's daily return showed no stable calendar pattern. Saturday averaged -0.13 % against -0.04 % to +0.07 % on the other days, over about 910 coin-days each. The yearly means ran from -0.08 % in 2020 to +0.07 % in 2021.

## Ideas
- No ideas: Across about 60 cells by regime, agitation, side, share, relative move, market move, year, coin and weekday, nothing stands out beyond what chance gives. The calm-market give-back (t -1.96 on 14 days) is the strongest cell, but it rests on one year and one coin, and the brief's broad-against-lone contrast is absent (F1, F4, F6).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

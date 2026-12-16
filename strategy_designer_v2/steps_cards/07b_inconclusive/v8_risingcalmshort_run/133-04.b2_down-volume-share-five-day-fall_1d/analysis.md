---
line: 7.b inconclusive
backtest: 133-04.b2_down-volume-share-five-day-fall_1d
idea tested: 133-04.b2_down-volume-share-five-day-fall
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4374 USD
---
## Findings
- **F1:** Step 5's result points the way the idea predicts but rests on few cases: the |forecast|-weighted excess 5-day fall is +3.04 % with t 3.14, from 62 cases on 54 days. On the explore half, the short cases' grid has 27 cases with a +2.78 % excess fall (t 1.98), drawn from only 5 coins (BTC 12, XMR 8, ZEC 4, ADA 2, XRP 1) and 5 windows. ATOM, DOGE and TRX never held a position on their 25, 21 and 67 rising-calm days.
- **F2:** The test is inconclusive because its grading check compares cases that barely differ. Among the short cases, |forecast| is almost the down-volume share itself (correlation 0.976), and the share spans only 0.52 to 0.61 (terciles 0.52, 0.56, 0.61). Over those terciles the excess fall is +3.0 %, -1.5 % and +3.1 %. Cases with an above-median share fell +0.75 % (t 0.34, 12 cases) against +4.42 % below the median (t 2.48, 15 cases), so the supporting check fails on noise.
- **F3:** Over all rising-calm grid bars with the 10-day return up, the down-volume share is graded the predicted way, with its correlation to the excess fall rising with the horizon. By share quintile (mean share 0.19, 0.31, 0.38, 0.45, 0.56), the 5-day excess fall is -4.1 %, -1.6 %, -1.4 %, -2.1 % and +1.7 %. The correlation is 0.06 at 1 day, 0.16 at 5 days and 0.30 at 10 days (56 cases). With the share above one half the excess fall is +1.6 % (t 1.31, 25 cases), against -2.3 % (t -1.69, 93 cases) below one half.
- **F4:** At 10 days, the short cases fell +3.9 % more than drift (t 1.23, 14 cases), or +5.9 % weighted by |forecast|. Inside them the grading points the idea's way: +4.6 % with an above-median share against +3.4 % below, unlike at 5 days (F2).
- **F5:** The move per case is large enough to pay once it is shown: the total move is +0.55 % per case against a 0.30 % trade cost (1.8 times), and the unusual move is +1.29 % (4.3 times). What is missing is cases. The book held a position on 20 % of the regime's days, the regime covers 11 % of coin-days, and 11 of the 19 coins with data in the folds were not in the test.

## Ideas
- `133-04.b2.b1_down-volume-share-more-coins` (from F1, F2, F5): In a rising, calm market, when a coin's 10-day return is still up, the larger the share of that period's volume traded on its down days, the more its price falls over the next 5 days.
- `133-04.b2.b2_down-volume-share-ten-day-fall` (from F3, F4, F5): In a rising, calm market, when a coin's 10-day return is still up, the larger the share of that period's volume traded on its down days, the more its price falls over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.

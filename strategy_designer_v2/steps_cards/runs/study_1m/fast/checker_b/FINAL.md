# Checker B: the single reading of learning_trees_4h, recounted (2022-01 to 2026-08-31, 2026-12-24)

**The published figures: HOLD, recounted to the second decimal. The 1.13 as money one could have had: BROKEN. At a price that could be had it is about 0.7 (t 1.5), and nothing pays after costs from 2025.** No variant was tried.

"Author" = its code on my candles, judged by my prices and counting. "Mine" = my own rebuild from the words. Sharpe at 9.5 bps a side with funding.

| | published | author | mine |
|---|---|---|---|
| Kraken mark (t) | 1.13 (2.4) | 1.13 (2.4) | 1.60 (3.4) |
| one hour late | 0.47 | 0.47 | 1.05 |
| 12 / 15 bps | 0.69 / 0.16 | 0.69 / 0.15 | 1.13 / 0.56 |
| Binance closes; late | 1.16; 0.36 | 1.15; 0.36 | 1.56; 0.77 |
| mark by year 2022..2026 | -0.24 2.29 3.48 0.37 -0.61 | -0.25 2.29 3.48 0.37 -0.61 | 0.96 2.04 3.26 1.23 -0.48 |
| bps a dollar traded; worst fall | 16; 42 % | 16.0; 42 % | 18.1; 31 % |

The same words written by two hands give 1.13 and 1.60: that is how far luck of detail moves the figure. The candidate is the author's; mine does not replace it.

## 1. Mark or trade (`ahead.py`, Kraken Futures' own 1m candles, all 63,637 changes of position)
**Is the mark ahead of the trades? Yes.** When the two differ by 5 bps or more, trades walk 94 % of the gap within 15 minutes, the mark 5 %. The mark is the right VALUE; the old trade is stale (15.6 bps away on average, 29.7 in 2022, 9.0 in 2026).
**Could one have it? Not at the signal's second.** One minute later the mark has moved 2.2 bps against us; 5 minutes later 2.3. The first minute with trades is 2.2 bps against us too, and at 0.3 bps from the mark of that same minute: the two agree once the same minute is compared.

| Filled at (valued at the mark), author | Sharpe (t) | 2022..2026 | from 2025 | 15 bps | one hour late |
|---|---|---|---|---|---|
| mark at the signal | 1.13 (2.4) | -0.25 2.29 3.48 0.37 -0.61 | 0.12 | 0.15 | 0.47 |
| **mark 1 minute later** | **0.71 (1.5)** | -0.72 1.70 2.93 0.06 -0.88 | -0.17 | -0.28 | 0.36 |
| mark 5 minutes later | 0.67 (1.4) | -0.93 1.67 3.15 -0.10 -0.63 | -0.23 | -0.31 | 0.25 |
| **first minute with trades** | **0.70 (1.5)** | -1.04 1.50 3.12 0.17 -0.73 | -0.05 | -0.28 | 0.45 |

Mine, 1 minute later 1.11 (2.3), first minute with trades 1.13 (2.4), 15 bps 0.06 and 0.08.
So neither published figure is the one: 1.13 is too high by the first minute's move, 0.46 too low because it also VALUES the book at stale trades.
**A fault in the published "first trade after" line:** its hours without a trade (1.5 % in 2022) are counted on the joined file's volume, which is Kraken SPOT's (`tools/join_kraken_prices.py`). On Kraken Futures itself: 24.1 % in 2022, 18.2 % in 2023, 2.9, 1.5, 0.6 % after. In those hours the "open" repeats an old price. With Futures' own volume: 0.49 against 0.46, so little changes in the figure.

## 2. Longs and shorts (mark)
Author: longs 1.31 (t 2.8), shorts 0.20 (0.4). Mine: 1.88, 0.09. The shorts do not pay. Holding all coins: 0.23.

## 3. One bet
Author, mark: the common bet alone 0.75 (t 1.6), of 1.13. What each coin adds earns 2 to 3 bps a dollar traded before costs (author and mine), far under the cost.

## 4. From 2025
Author: 0.12 at the mark (your figure), -0.17 a minute later. Before costs 1.37, one hour late 0.84. Mine: 0.75, 0.44 a minute later, before costs 2.21. The forecast still says something; it no longer pays its way. 2026 is below zero after costs in every form.

## The rule written beforehand
Sharpe 0.5 or more on both and above 0 one hour late: still met with fills a minute later (0.71; 0.36), so "holds, weakly" stands by its letter. But t 1.5 does not tell it from luck, and 2023 and 2024 carry all of it.

## Not known
Quotes: no order book of these years, so the half-spread is only what 9.5 bps holds (fee 5, slippage 4.5). A minute's average hides which side was hit; at that minute's worst price the Sharpe is -2.5 (a floor, not an estimate).

An error of mine, corrected before this page: in the first run the "worst price, one hour late" line took the wrong side of the minute (it showed 0.86; it is -2.79). No other line used it.

Files: `fetch_final.py`, `final_base.py`, `final_teach.py`, `final_judge.py` (`final_author.txt`, `final_mine.txt`), `ahead.py` (`ahead_author.txt`, `ahead_mine.txt`).

## From the published list of changes (`final_changes.py`, asked 01:40 Paris)
`learning/tables/final_changes.csv.gz`: 74,584 changes; my run of the author's code gives the same position in all 1,022,425 hours and coins. 63,637 of them fall where Kraken Futures had a mark. With my prices and counting: mark 1.127, the published days 1.131 (1,624 days of 1,624 in common, link 1.00000, largest difference of one day 0.19 %). Filled one minute later (mark) 0.71, first minute with trades 0.70: the table of part 1, unchanged.

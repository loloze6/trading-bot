# Checker B: learning_trees_4h, tried to break it (2026-12-24)

**Whole: HOLDS to 2021. No leak found, the price could be had, no simple rule explains it. But it is mostly ONE bet on all coins at once, and it does not live above about 15 bps a side.** Nothing after 2021-12-31 was read.

Rebuilt from the words (`base.py`, `rebuild.py`) before the author's code was opened; then the author's own code was run and its positions judged by my prices and counting (`author.py`). Sharpe after 9.5 bps a side unless said.

| Binance closes | claimed | my rebuild | author's code, my counting |
|---|---|---|---|
| Sharpe (t; t by week) | 3.82 (7.4) | 3.93 (7.6; 7.4) | 3.79 (7.3; 6.5) |
| 1 / 2 / 3 h late | 2.91 / 0.9 / 0 | 3.12 / 1.50 / 0.67 | 2.87 / 0.84 / -0.07 |
| bps a dollar traded, before costs | 24 to 27 | 24.6 | 24.5 |

The rebuild and the author's positions go the same way 95 times in 100 when both are in. With fast.py, the author's positions give 3.80 and Kraken 3.03: the claims.

**An error of mine, corrected:** my first message said 3.39. In the hour after Binance had been closed, my scorer counted 1 coin instead of up to 20, so that hour weighed up to 20 times too much. All files here were made again after the correction.

| Doubt | Answer | Numbers |
|---|---|---|
| 1. The price | HOLDS | author's positions filled at the average price of minute 1 / 2 / 5 / 15 after the close: 3.70 / 3.32 / 2.95 / 3.25. At 15 bps: 2.30 / 1.92 / 1.53 / 1.83. At 20: 1.01 / 0.62 / 0.23 / 0.53. A buyer in a hurry paid 1.6 bps more than minute 1's average |
| 2. Kraken's stale prices | HOLDS | Kraken's last trade 2.76, Kraken's FIRST trade after the signal 3.08 (15 bps: 1.74; 20: 0.51). Stale prices cost the claim, they do not make it. 1.5 % of the changes fall in an hour with no Kraken trade. My rebuild, changing only where the usual hour has 60+ / 300+ trades: 2.84 / 1.90 |
| 3. Gone after two hours | HOLDS, explained | after an entry, bps by hour from minute 1's price: 8.1, 11.8, 3.3, 2.9, 3.0, then about 0 (each +- 1.5 to 2.3). 20 of the 29 bps come in the first two hours. It does not vanish: before costs the Sharpe is 6.1, 5.4, 3.5, 2.4 at 0 to 3 h late; what is left no longer pays 19 bps |
| 4. A leak | HOLDS | past signals unchanged when the future is altered: difference 0. Teaching stopped 30 days before each quarter: 3.34. Outcomes moved: see below |
| 5. What carries it | HOLDS, with one real weakness | my rebuild, first 5 minutes' price (3.57): longs 3.22, shorts 1.63; every coin above 0; worst when one coin is left out 3.40; without the best 20 days 2.85; hours around Binance's closures change nothing (3.70 to 3.63). **The weakness: the average position held alike on all coins gives 2.53 alone (author's positions); what each coin adds to it earns 5.7 bps a dollar traded, under the cost.** Count it as one bet. 2020 Q2: -2.8; worst fall 43 to 45 % |
| 6. A simpler thing | HOLDS | none found. 12 plain rules against the last 1, 4, 24 hours: -0.93 to 0.89. 10 trend or dip rules on the average coin: at best 0.67. The same trees with 2 to 4 signals: -0.49 to 0.12, with 8: 0.52. Without everything about the last hour: 3.48. It needs many small signals together |

**Coins never taught nor chosen (`others.py`): 171 other Binance pairs, dead ones included, models taught on our 20 only: 4.36, one hour late 2.73 (closes, no funding).** So it is not a fit to 20 survivors. They are the same dates: this does not test the years. Only 8 of them died before 2021-12 (1.38 alone).

**Neighbours (mine):** 3 h 3.87, 6 h 3.04; entry at 13 / 25 / 30 / 40 bps: 3.13 / 3.79 / 3.94 / 3.88.

## The shuffled outcomes, in full, because the first answers were not clean
Sharpe BEFORE costs; must be around 0.
| Outcomes | Draws | Average | Lowest, highest |
|---|---|---|---|
| whole weeks, drawn from all years (as asked) | 3 | +0.68 | 0.39, 0.92 |
| whole weeks, from the past only | 6 | +0.62 | -0.02, 1.47 |
| the same, without hour and weekday | 6 | +0.45 | -0.17, 1.11 |
| blocks of 173 hours | 6 | +0.33 | -0.17, 0.69 |
| turned round by 5 weeks or more, past average taken out | 12 | **-0.04** | -1.04, 0.67 |

All lose after costs in the last test (-0.86 to -2.45). Whole weeks are not a true zero: they keep the hour and weekday, the past average move, and leave about one week in place. The last test takes all three away and finds nothing. Its expectation was written before it ran, but it is the fourth form tried; I did not measure how much each of the three weighs. Even the highest draw (1.47) is far from the candidate's 6.1 before costs.

## Not looked at
Kraken's own minutes (only its hours' first trade); the size that could be traded; Kraken Futures' prices (none here to 2021); the linear model; the author's 16 neighbours.

## For the single reading, if it is given
fast.py judges at each hour's last trade. The first trade AFTER the signal is the honest price: read it beside, in the same run. Costs decide: say the result at 15 bps too.

## Files
`fetch.py`, `fetch_others.py` (candles, outside git), `minutes.py` (fills), then one script and one .txt a doubt: `fills`, `kraken`, `carry`, `outage`, `simple`, `market`, `trees_few`, `few_best`, `groups`, `others`, `shuffle`, `shuffle_past` (its results: `shuffle_past`, `shuffle_noclock`, `shuffle_odd`, `shuffle_farmean`), `prefix`, `author`.

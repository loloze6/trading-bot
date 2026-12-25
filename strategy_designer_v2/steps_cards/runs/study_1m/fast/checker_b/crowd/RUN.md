# Checker B: `pair_crowd_120` rebuilt on 2022-2024 (2026-12-25)

**By the form I fixed before any number: t 2.82 for 2.9 asked. It does not go on.** No day after 2024-12-31 was fetched; ICP, CVX, QNT, MANA not read.
**To know before closing it: the miss rests on one word.** I ranked the SHARE of accounts long, as the text says. The author's code ranks the LOGARITHM of long over short, and did so before their first result (commit 45803dbb7da). With the logarithm my own code gives **t 2.95**, over the bar. I saw both numbers, so I do not change my form; the study session decides knowing both.

| Mark, as written | Share (mine, decides) | Logarithm (the author's code) |
|---|---|---|
| 1. t, 2.9 | **2.82: missed** | 2.95 |
| 2. One hour late, above 0 (Sharpe) | 1.60 | 1.68 |
| 3. 2022, 2023, 2024, above 0 | 1.91, 1.07, 1.81 | 2.00, 1.18, 1.85 |
| 4. Our 25 coins, Kraken's prices, Sharpe 0.5 | 1.06 | 1.09 |
| 5. Ordinary coins only, above 0 | 0.04 (t 0.1) | 0.19 (t 0.3) |
| 6. Available live | on paper, not shown (below) | the same |

**The author's work is sound.** On their form and prices, own fetch and own code: t 2.95 against 2.93, link of the days 0.9996.

## What does not depend on that word: the bill is not whole
The book is counted as if every position kept its size hour after hour, but the trades that do that are not charged (the author shows them apart). Charged at 9.5 bps:
| t | Share | Logarithm |
|---|---|---|
| Those trades charged | 2.52 | 2.65 |
| Held by the day instead, set back at midnight, every trade paid (thought of after the number) | 2.47 | 2.60 |

Neither form reaches 2.9 once all its trades are paid. This was not one of the written marks.

## Other lines
| t | Share | Logarithm |
|---|---|---|
| Without LUNA; 12 May 2022 at 0 | 2.65; 2.69 | 2.78; 2.83 |
| Double cost | 2.10 | 2.23 |
| 80 hours; 160 hours | 3.09; 2.68 | 3.23; 2.79 |
| Figure read one hour later | 2.78 | 2.91 |
| Sharpe without its 20 best days | 0.53 | 0.62 |

- 36 equal readings (share or logarithm; 20, 25, 30 coins; z over 20, 30, 40 days; prices at the open or tradable): t 2.49 to 3.18, middle 2.94, 21 of 36 at 2.9 or more. So the idea sits ON the bar, and the bar was set for 21 variants; it is the best of 25.
- LUNA at the average price of its wild hours changes nothing (2.818 against 2.817): it lost 4.0 % of the account on 11 May 2022 and gained 5.0 % on the 12th.
- Months when the list fell (20 of 36): +0.20 % a month (t 0.2); rose: +5.45 %. As the author says: it earns when coins rise.

## Worth, if true
Gain a day 0.083 % of the account = 37 bps a dollar traded x 0.22 of the account traded a day, one dollar held a dollar of account (long and short together); worst fall 20.5 %. That is about 4 % of the way to 2 % a day. With the uncharged trades paid: 24 bps x 0.32.
Link with the bot: 0.13 by days, 0.15 by weeks: a different bet. Left once the list's market and the bot are taken out: 0.070 % a day (t 2.35).

## Was the figure available live?
- On paper: Binance's public documentation has the same ratio, 5-minute rows stamped at the END of their period, the last 30 days kept. The delay is not stated. Ten minutes were allowed; one hour more costs 0.04 of t.
- Not shown: that the archive's values are those served at the time. The archive's files of May 2022 were written on 20 and 21 June 2023, those of November and December 2024 on 25 and 26 November 2026. The author found Binance's live service refuses this kind of host; I did not try it.

## Files
`PLAN.md` (before any number), `fetch.py`, `base.py`, `mine.py` -> `primary.txt`, `daily_mine.csv`; `more.py` -> `more.txt`; `rest.py` -> `rest.txt`. Data in /root/d/crowd, outside git: 385 names' hours, 188 coin-days not on file; one hour without a price for listed coins (28 October 2024, 20:00 UTC, all coins); 58,144 of 59,891 coin-days of account files.

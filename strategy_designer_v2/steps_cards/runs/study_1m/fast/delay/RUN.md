# Delay: how fast each gain goes (direction 13; started 2026-12-24, 01:38 Paris)
Rules in each script's header, committed before its result. A measure: 0 variant. Days to 2024-12-31 for the bot (known already); to 2021 for the ideas. Prices: `fetch.py`, one-minute.

## The bot itself (`bot.py`, `bot.json`): its delay costs it almost nothing
92 strategies the replay held, their recorded positions, Binance's one-minute prices; bps a dollar traded, before costs. Lost = what an order sent d minutes after the bar's close gives up (t over days).
| | Orders | Gain at once | 1 min | 2 | 5 | 15 | 30 | 60 | 240 |
|---|---|---|---|---|---|---|---|---|---|
| What the bot sends, to 2021 | 196,054 | 66.8 | 1.7 (3.5) | 1.3 (1.8) | -0.3 | -0.1 | 0.9 | 0.8 (0.4) | 5.5 (1.5) |
| the same, 2022 to 2024 | 289,526 | 41.7 | 0.4 (1.9) | 0.7 (2.0) | 0.3 | 0.2 | 1.7 (1.5) | 2.2 (1.4) | 2.0 (0.7) |
| Daily, to 2021 | 12,476 | 121.1 | 2.8 (2.4) | 1.5 | -2.9 | -0.1 | 0.5 | 0.8 | 12.0 (1.5) |
| Daily, 2022 to 2024 | 22,455 | 66.9 | 0.3 (0.6) | 0.6 | 0.1 | 0.9 | 3.2 (1.6) | 1.9 | -0.6 |
| **4 hours, to 2021** | 28,456 | 62.5 | **4.8 (6.7)** | 5.2 (4.5) | 4.2 (2.6) | 3.3 | 5.4 (2.0) | 5.9 (1.9) | 4.3 |
| **4 hours, 2022 to 2024** | 37,617 | 29.3 | **1.9 (5.8)** | 2.7 (5.3) | 1.6 (2.3) | 1.1 | 0.5 | -1.0 | -5.3 (-1.1) |
| Hourly, to 2021 | 183,975 | 27.2 | 0.2 (0.4) | 0.2 | 0.5 | -0.8 | 0.1 | -0.4 | 1.1 (0.3) |
| Hourly, 2022 to 2024 | 267,000 | 18.3 | 0.2 (1.1) | 0.2 | 0.1 | -0.7 | 0.4 | 3.0 (2.2) | 5.7 (1.9) |

- By the rule written before (over 1 bps at 1 minute, t 2, in both periods) the bot as a whole does not lose by its delay. The strategies on 4 hours do: orders that open or add lose 8.6 bps (t 7.3) to 2021 and 4.2 (t 8.3)
  in 2022 to 2024 in the first minute; those that close nothing (0.9, -0.4). Every year from 2019: 4.0, 4.6, 6.2, 1.2, 1.8, 2.2.
- Even the hourly strategies keep their gain: 15 of 18 bps are left an hour late in 2022 to 2024, all of it to 2021.
- **Waiting never pays:** no delay gains with |t| 3 in any line. Orders that close gain 3 to 6 bps after an hour in three lines of eight (best t -2.3): not enough.
- Wrong in what I expected: I expected 6 bps lost in an hour by the daily ones and most of the hourly gain gone in 4 hours. Neither.

Limits: strategies confirmed on all years; from 2022 the positions are those decided on spot prices.

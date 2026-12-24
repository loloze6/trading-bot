# Hours to leave out of Binance's order book archive (`data.binance.vision`, futures `um/daily/bookDepth`), 2023-01 to 2026-08, our 25 coins
Hours in UTC, hour H = rows stamped in (H - 61 min, H - 1 min]. Found by a rule on the rows alone, no price (2026-12-24): more than half the hour's rows repeat the row before (FROZEN), or in more than half of them one side holds under a tenth of the money within 1 % (ONE SIDE EMPTY). Nothing before 2025.
| from | to | fault | coins |
|---|---|---|---|
| 2025-04-16 12:00 | 2025-05-19 11:00 | frozen, 792 hours | all 25 |
| 2025-07-31 18:00 | 2025-08-05 07:00 | one side empty | XRP |
| 2025-08-25 18:00 | 2025-08-26 08:00 | one side empty | about 16 |
| 2025-08-29 09:00 | 2025-08-29 13:00 | one side empty | about 10 |
| 2025-10-09 11:00 | 2025-10-15 13:00 | one side empty, coin after coin, all back at the same hour | all but ALGO, GRT, TRX |
| 2025-10-30 00:00 | 2025-10-30 07:00 | one side empty | about 16 |
| 2025-10-30 00:00 | 2025-12-01 13:00 | one side empty, 782 hours | ETH |
| 2025-07-23 08:00, 2025-08-26 12:00, 2025-12-01 13:00, 2026-03-20 03:00-04:00, 2026-04-22 08:00-09:00 | | frozen, 1 or 2 hours | all or nearly |
Simplest safe rule: leave out 2025-04-16 to 05-19, 2025-10-09 to 10-15, and ETH from 2025-10-30 to 12-01. Exact flags by coin and hour: `common.py`, `raw`.
The money within 0.2 % exists only from 2026-01-15 07:00.

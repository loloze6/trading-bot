# Data hourly 9 coins: the hourly and 4-hour files of the 9 portfolio coins that had only daily ones, and v8's 4 hour-level records completed (2026-12-05, branch `data-hourly-9-coins`)

(Written before the run, from the designer's brief of 2026-12-05, the operator's "decision 4". The reading is added
below after the run.)

## Purpose
v8 holds 4 hourly or four-hour strategies. Their common records (`orchestration/common_record/card.md`: every
candidate on the same 25 portfolio coins) never ran on 9 of the 25 coins (ALGO, ATOM, BCH, CRV, DOT, FIL, GRT, LDO,
PEPE): those coins have only daily files in `trading-bot/local_data/`. So 36 (strategy, coin) pairs of v8 are
untested. Fetch the data, complete the 4 records, and say what changes.

## How (the way the present hourly files were made)
1. The archive: Kraken's full OHLCVT archive (5 parts, the edition of `DATA_COINS_RUN.md` and `FINAL_TEST_PREP_RUN.md`),
   only the 9 `<COIN>USD_60.csv` members read by HTTP byte ranges (`runs/final_test_prep/fetch_members.py`).
2. Rows kept to 2025-12-31 23:00 UTC, as `FINAL_TEST_PREP_RUN.md` did (where the archive part of every hourly file
   ends), then `tools/ingest_kraken_archive.py --resolution 60 --assets <9> --archive-dir <the members>` (its holdout
   guard applies).
3. `tools/extend_kraken_hourly.py --coins <9> --until 2026-11-17`: Kraken's quarterly archives 2026Q1 to Q3, then
   public trades to 2026-11-17 (the last day of BTC's hourly file), the way BTC, ETH, LTC, XMR, XRP and ZEC were
   extended. Its check (the last archive day rebuilt from trades must equal the archive) applies.
4. `tools/derive_kraken_bars.py --hours 4 --pairs <9>`.
5. Every present file in `local_data/` checked by sha256 before and after; `coverage.yaml`: entries added, none changed.
6. The 4 records rerun as `TOPIC62_STABLE_BARS_BUILD_RUN.md` "The rerun" did (earlier records moved aside outside
   git, then `common_record.py --register --keys-file`), then `ideas_similarities_check.py --all`, `boxes.py`,
   `update.py --measure-again v8`.

## Expected outcomes
| # | Expected |
|---|---|
| 1 | 9 hourly files `kraken_<COIN>USD_1h.csv` and 9 four-hour files `kraken_<COIN>USD_4h.csv`, each from the pair's first hour on Kraken to 2026-11-17 23:00 UTC, with their coverage entries |
| 2 | Every present data file unchanged (sha256), no existing line of `coverage.yaml` changed |
| 3 | The new hourly files agree with their daily files on the common days (daily aggregation of the hours = the daily bar, apart from the archive's edition difference noted in `DATA_COINS_RUN.md`) |
| 4 | The 4 records gain coin-windows on the 9 coins (up to 36 pairs; the windows count depends on each coin's history) |
| 5 | Their verdicts (step 5, step 6) probably unchanged; v8's measures moved a little |
| 6 | A blocked host (Kraken's archive or its public API) stops that part; said, not worked around |

## Reading (after the run)

### Step 2, the files: 18 of 18 written
| Step | What was done | Result |
|---|---|---|
| Archive | Kraken's full OHLCVT archive, the same edition (5 parts, 9,546,553,626 bytes, 12,352 members): only the 9 `<COIN>USD_60.csv` members read by byte ranges (`runs/final_test_prep/fetch_members.py`, 17.6 MB read, CRC32 checked) | 9/9 present under their usual names; each ends 2026-09-30 |
| Ingest | rows kept to 2025-12-31 23:00 UTC (as `FINAL_TEST_PREP_RUN.md`), then `tools/ingest_kraken_archive.py --resolution 60 --assets ALGO ATOM BCH CRV DOT FIL GRT LDO PEPE --archive-dir <members>` | 9/9 ingested; its holdout guard passed |
| Extend | `tools/extend_kraken_hourly.py --coins <9> --until 2026-11-17` (08:11 to 09:02 UTC) | 9/9: archives 2026Q1, Q2, Q3, then public trades 2026-10-01 to 2026-11-17 (51 to 571 calls a coin); for every coin the check day 2026-09-30, rebuilt from trades, equals the archive (24 of 24 hours). Last hour 2026-11-17 23:00 for all 9, as BTC |
| 4-hour | `tools/derive_kraken_bars.py --hours 4 --pairs <9>` | 9/9, to 2026-11-17 20:00 |
| Coverage | `coverage.yaml` | 234 lines added (per coin: 5 entries for the 1h file, as BTC's; 1 for the 4h file); 0 lines changed or removed |
| Present files | sha256 of every file in `local_data/` before and after (`holdout_sealed/` not opened) | **92/92 data files identical**; `coverage.yaml` changed by the added lines only |
| Seal | rows of the 18 new files inside the holdout, counted with the ingest's own bounds (`_holdout_bounds()`, read from the policy; no date printed) | 0 in every file |
| Code | none changed | no tool needed a new option |

No host refused (assets.kraken.com, api.kraken.com).

### Per coin (hourly files)
Missing hour = an hour between the first and the last with no row (Kraken writes no row for an hour without a trade).
The last two columns flag rows worth a look, not errors (first 3 shown).

| coin | first hour | last hour | rows | missing hours | holes | largest hole (hours, from) | high > 3x close or low < close/3 | close-to-close moves > 50% | 4h bars |
|---|---|---|---|---|---|---|---|---|---|
| ALGO | 2020-01-22 15:00 | 2026-11-17 23:00 | 59,163 | 630 (1.05 %) | 453 | 6 (2024-04-14 02:00) | 0 | 0 | 14,941 |
| ATOM | 2019-04-22 18:00 | 2026-11-17 23:00 | 65,265 | 1,125 (1.69 %) | 854 | 6 (2024-04-14 02:00) | 0 | 0 | 16,588 |
| BCH | 2017-08-01 16:00 | 2026-11-17 23:00 | 81,339 | 149 (0.18 %) | 78 | 19 (2018-01-11 06:00) | 1 (2017-08-01 16:00, the listing print) | 0 | 20,359 |
| CRV | 2020-09-17 14:00 | 2026-11-17 23:00 | 53,095 | 963 (1.78 %) | 786 | 6 (2025-11-01 14:00) | 0 | 0 | 13,512 |
| DOT | 2020-08-18 17:00 | 2026-11-17 23:00 | 54,742 | 33 (0.06 %) | 11 | 6 (2025-11-01 14:00) | 1 (2020-08-18 17:00, first hour) | 0 | 13,691 |
| FIL | 2020-10-15 17:00 | 2026-11-17 23:00 | 53,085 | 298 (0.56 %) | 251 | 6 (2024-04-14 02:00) | 1 (2025-10-10 21:00, the crash day) | 0 | 13,343 |
| GRT | 2020-12-18 21:00 | 2026-11-17 23:00 | 51,524 | 319 (0.62 %) | 280 | 6 (2024-04-14 02:00) | 0 | 0 | 12,958 |
| LDO | 2022-05-05 14:00 | 2026-11-17 23:00 | 39,016 | 762 (1.92 %) | 582 | 14 (2022-05-21 19:00) | 1 (2025-10-10 21:00) | 2 (2022-05-05 15:00, 2022-05-06 04:00: its first day) | 9,936 |
| PEPE | 2023-05-16 15:00 | 2026-11-17 23:00 | 30,640 | 113 (0.37 %) | 83 | 6 (2024-04-14 02:00) | 0 | 0 | 7,686 |

The 6-hour holes on 2024-04-14 and 2025-11-01 are in several coins at once (Kraken's own pauses, as the daily files'
wild prints on 2025-10-10 are the market-wide crash day). No hole is longer than a day.

### Each hourly file against its daily file, and against the full archive
| coin | common days | days in one only | days whose open, high, low or close differ | volume differs | trade count differs | 2026 hours: full archive (Jan-Sep) vs this file (quarterly archives) |
|---|---|---|---|---|---|---|
| ALGO | 2,492 | 0 | 0 | 0 | 0 | 6,552 of 6,552 equal |
| ATOM | 2,767 | 0 | 0 | 0 | 0 | 6,552 of 6,552 equal |
| BCH | 3,396 | 0 | 0 | 0 | 0 | 6,549 of 6,549 equal |
| CRV | 2,253 | 0 | 0 | 0 | 0 | 6,551 of 6,551 equal |
| DOT | 2,283 | 0 | 0 | 0 | 0 | 6,552 of 6,552 equal |
| FIL | 2,225 | 0 | 0 | 0 | 0 | 6,535 of 6,535 equal |
| GRT | 2,161 | 0 | 0 | 0 | 0 | 6,552 of 6,552 equal |
| LDO | 1,658 | 0 | 0 | 0 | 0 | 6,488 of 6,488 equal |
| PEPE | 1,282 | 0 | 0 | 0 | 0 | 6,552 of 6,552 equal |
Daily = the 24 UTC hours aggregated by `derive_kraken_bars.aggregate` (the tool's own `--compare-daily` rule), on every
day both files have, to 2026-11-17 (the daily files go to 2026-11-26). The hourly and daily files of these coins come
from the same archive edition, so they agree exactly, including the 48 days made from public trades (hourly) and from
the OHLC API (daily).

### Why this can't leak
Raw price files only: each row a finished UTC hour (a 4h row: a block of finished hours, stamped at its opening); the
last day written, 2026-11-17, is 18 days before today; the engine hands each bar's decision the rows up to that bar.
The ingest's holdout guard checked the archive rows against the policy; the extended rows were counted against the
same bounds (0 inside). `local_data/holdout_sealed/` was not opened.

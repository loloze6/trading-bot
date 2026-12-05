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
(to be written)

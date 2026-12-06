# Data 2026, 16 coins: the 2026 hours of the 16 present portfolio coins completed, and the 5 hour-level records of v8 and v16 rerun (2026-12-06; the work data-2026-16-coins, pushed on branch `data-hourly-9-coins`, the session's branch, by the designer's note)

(Written before the run, from the designer's brief of 2026-12-06, the operator's "Go for ... 3", which follows "ODD 1"
of `DATA_HOURLY_9_COINS_RUN.md`. The reading is added below after the run.)

## Purpose
Of the 25 portfolio coins (`common/coins.py`, `portfolio_group()`), the 16 that had hourly files before
`DATA_HOURLY_9_COINS_RUN.md` are uneven in 2026:
- **Hourly files.** Only 6 have 2026 hours (BTC, ETH, LTC, XMR, XRP, ZEC). The 10 others end at 2025-12-31 23:00:
  AAVE, ADA, AVAX, DOGE, INJ, NEAR, ONDO, SUI, TAO and TRX.
- **4-hour files.** None of the 16 goes past 2025-12-31, BTC's included (derived before BTC's hourly file was
  extended).

So the hourly books miss 2026 windows on 10 coins, and the 4-hour book on all 16, while the 9 new coins have them.
Complete the files and rerun the 5 hourly and 4-hour books of v8 and v16. The other 35 hourly and 4-hour records stay
as they are: the operator's rule from the stable-bars sample, rerun only the books near the portfolio's choice.

The 7 other hourly files that end at 2025-12-31 (DASH, FET, LINK, SHIB, SOL, UNI, XLM) are not portfolio coins: they
are not touched.

## How (as `DATA_HOURLY_9_COINS_RUN.md`)
1. `tools/extend_kraken_hourly.py --coins AAVE ADA AVAX DOGE INJ NEAR ONDO SUI TAO TRX --until 2026-11-17`. It reads
   Kraken's quarterly archives 2026Q1 to Q3, then public trades to 2026-11-17. Its check applies: the last archive day,
   rebuilt from trades, must equal the archive.
2. `tools/derive_kraken_bars.py --hours 4 --pairs <the 16>`: each 4-hour file derived again from its hourly file.
3. Checks:
   - **Unchanged files.** The sha256 of every data file in `local_data/`, before and after; the 26 files that change are
     checked on their rows before 2026, which must be identical.
   - **Coverage.** `coverage.yaml`: entries added, none removed.
   - **Seal.** Rows inside the holdout counted with the ingest's own bounds (no date printed); `holdout_sealed/` not
     opened.
   - **Daily files.** The 2026 hours aggregated to days must equal the daily file.
   - **Quality.** A table per coin, and the leak note.
4. Records: the 5 earlier records are moved aside outside git, then
   `common_record.py --register --keys-file <the 5> --only <key>`, one book at a time. The 5 books:
   - 018-05 plunge-in-uptrend-rebounds (1h; v8, v16)
   - 092-01 long-run-pause-continues (4h; v8, v16)
   - 026-03 saturday-continuation-with-weekly-trend (1h; v8)
   - 026-04 heavy-weekend-falls-continue (1h; v8)
   - 026-04 heavy-weekend-extends-week (1h; v16)
5. `update.py --measure-again v8 v16`, before and after; the version folders are not committed.
6. Both test suites, each alone.

## Expected outcomes
| # | Expected |
|---|---|
| 1 | 10 hourly files extended to 2026-11-17 23:00; 16 four-hour files to 2026-11-17 20:00 |
| 2 | Every other data file unchanged (sha256); in the 26 changed files, every row before 2026 unchanged; `coverage.yaml` lines only added |
| 3 | The 2026 hours agree with the daily files (0 days differ, as for the 9 coins) |
| 4 | The 5 records gain 2026 windows: on the 10 coins for the hourly books, on the 16 coins for 092-01 (up to 2 windows a coin) |
| 5 | No verdict moves; the measures move a little (2026 is a short stretch of 2016-2026) |
| 6 | A blocked host stops that part; said, not worked around |
| 7 | No record runs longer than about 75 minutes (each split into its own task) |

## Reading (after the run)

### Step 1, the files: 10 hourly files extended, 16 four-hour files derived again
| Step | What was done | Result |
|---|---|---|
| Extend | `tools/extend_kraken_hourly.py --coins AAVE,ADA,AVAX,DOGE,INJ,NEAR,ONDO,SUI,TAO,TRX --until 2026-11-17` (15:36 to 17:36 UTC) | 9 coins done; the task reached the 2-hour limit during TRX, which had written nothing (its file's sha256 unchanged); TRX then run alone (17:37 to 17:45 UTC). For all 10: archives 2026Q1-Q3 (6,552 hours), then public trades 2026-10-01 to 2026-11-17 (1,152 hours; 238 to 1,164 calls a coin); the check day 2026-09-30 rebuilt from trades equals the archive (24 of 24 hours) |
| 4-hour | `tools/derive_kraken_bars.py --hours 4 --pairs <the 16>` | 16/16 to 2026-11-17 20:00 (1,926 bars of 2026 each) |
| Present files | sha256 of every file in `local_data/` before and after (`holdout_sealed/` not opened) | **84/84 other data files identical** (the 6 hourly files already extended included) |
| Changed files | the 26 changed files' rows before 2026 (sha256 of those rows) | **26/26 equal**; only 2026 rows added (7,704 hourly, 1,926 four-hour) |
| Coverage | `coverage.yaml` | 224 lines added, 0 changed or removed |
| Seal | rows of the 26 files inside the holdout, counted with the ingest's own bounds (no date printed) | 0 |
| Code | none changed | the `--coins` option takes a comma-separated list (a first call with spaces stopped at once, nothing written) |

No host refused (assets.kraken.com, api.kraken.com).

### The 10 extended coins, 2026 only
| coin | 2026 hours | missing hours | wild prints (high > 3x close or low < close/3) | close moves > 50 % | 2026 days vs daily file: common / OHLC differ / volume and trade count differ |
|---|---|---|---|---|---|
| AAVE | 7,704 | 0 | 0 | 0 | 321 / 0 / 1 (2026-06-23: 2 trades) |
| ADA | 7,704 | 0 | 0 | 0 | 321 / 0 / 2 (2026-06-23: 29 trades; 2026-09-10: 1) |
| AVAX | 7,704 | 0 | 0 | 0 | 321 / 0 / 0 |
| DOGE | 7,704 | 0 | 0 | 0 | 321 / 0 / 0 |
| INJ | 7,704 | 0 | 0 | 0 | 321 / 0 / 1 (2026-06-23: 1 trade) |
| NEAR | 7,704 | 0 | 0 | 0 | 321 / 0 / 1 (2026-09-10: 3 trades) |
| ONDO | 7,704 | 0 | 0 | 0 | 321 / 0 / 1 (2026-06-23: 2 trades) |
| SUI | 7,704 | 0 | 0 | 0 | 321 / 0 / 0 |
| TAO | 7,704 | 0 | 0 | 0 | 321 / 0 / 0 |
| TRX | 7,704 | 0 | 0 | 0 | 321 / 0 / 0 |
Every hour of 2026 to 2026-11-17 is there. Prices agree with the daily files on every day. On 2 days of the archive
part (2026-06-23 and 2026-09-10), 5 coins' daily files count 1 to 29 trades more than the quarterly archive's hours (the
two come from different archive editions, the difference `DATA_COINS_RUN.md` noted; volume only, never a price). The
hourly books read the hourly files; the daily files were not changed.
(`runs/data_2026_16_coins/check.py`, `checks.json`, `extend.log`.)

### Why this can't leak
Raw price files only: each row a finished UTC hour (a 4h row: a block of finished hours, stamped at its opening); the
last day written, 2026-11-17, is 19 days before today; the engine hands each bar's decision the rows up to that bar.
The rows before 2026 are unchanged; the 2026 rows were counted against the holdout's bounds (0 inside).
`local_data/holdout_sealed/` was not opened.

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

### Step 2, the 5 records, before and after
One record at a time, each its own task; 11,655 s in all (3 h 14 min), the longest 66 min.
| Book | Coin-windows | Step 5 | Step 5 statistic | Step 6 | Sharpe | minus holding | Calmar | Time |
|---|---|---|---|---|---|---|---|---|
| 018-05 plunge-in-uptrend-rebounds_1h | 444 → 464 | confirmed → confirmed | 6.23 → 6.09 | pays → pays | 1.243 → 1.255 | 0.259 → 0.268 | 1.04 → 1.06 | 1,967 s |
| 092-01.e1.e1.e1 long-run-pause-continues_4h | 433 → 465 | confirmed → confirmed | 3.04 → 3.25 | pays → pays | 1.310 → 1.351 | 0.249 → 0.266 | 1.03 → 1.05 | 1,234 s |
| 026-03 saturday-continuation-with-weekly-trend_1h | 371 → 391 | confirmed → confirmed | 5.92 → 5.70 | not enough → not enough (Calmar) | 0.891 → 0.853 | 0.054 → 0.012 | 0.52 → 0.50 | 3,965 s |
| 026-04 d2 heavy-weekend-falls-continue_1h | 444 → 464 | confirmed → confirmed | 5.63 → 5.52 | not enough → not enough (minus holding, Calmar) | 0.439 → 0.439 | -0.544 → -0.548 | 0.37 → 0.37 | 2,158 s |
| 026-04 d1 heavy-weekend-extends-week_1h | **291** → 464 | confirmed → confirmed | 2.94 → 2.25 | not enough → not enough (minus holding; now Calmar too) | 0.941 → 0.771 | -0.159 → -0.215 | 0.91 → 0.65 | 2,331 s |

**No verdict moved.** The two paying books pay a little more; the three weekend books stay below the bar.
The last book's earlier record (2026-12-05 13:06 UTC) predates the 9 coins' hourly files (`DATA_HOURLY_9_COINS_RUN.md`
reran only v8's 4 books; this one is in v16 only), so its change mixes two things: 9 coins added (153 windows, 621
trades, net -48.1 % summed) and the 2026 hours (20 windows). Its Calmar falling below the bar comes from both.
In all 5 books, **0 windows that existed before changed** (same trades, same net return): only windows were added.
BTC, ETH, LTC, XMR, XRP and ZEC gain windows only in 092-01: their hourly files already held 2026, their 4h files did not.

### The added 2026 windows per coin (windows / trades / net return %, windows summed)
| coin | 018-05 | 092-01 | 026-03 | 026-04 falls | 026-04 extends |
|---|---|---|---|---|---|
| AAVE | 2 / 62 / -28.2 | 2 / 29 / +16.2 | 2 / 26 / -10.9 | 2 / 7 / -2.5 | 2 / 12 / -11.6 |
| ADA | 2 / 67 / -38.3 | 2 / 26 / +7.0 | 2 / 32 / -8.0 | 2 / 2 / -2.6 | 2 / 10 / -7.8 |
| AVAX | 2 / 85 / -24.5 | 2 / 13 / -3.9 | 2 / 43 / -17.3 | 2 / 6 / +0.3 | 2 / 7 / -1.9 |
| BTC | - | 2 / 35 / +30.3 | - | - | - |
| DOGE | 2 / 71 / -32.8 | 2 / 28 / +1.9 | 2 / 39 / -13.8 | 2 / 4 / -0.8 | 2 / 9 / -7.5 |
| ETH | - | 2 / 33 / +28.8 | - | - | - |
| INJ | 2 / 76 / +11.7 | 2 / 29 / +20.8 | 2 / 25 / -10.4 | 2 / 8 / -3.6 | 2 / 14 / -5.5 |
| LTC | - | 2 / 37 / -2.0 | - | - | - |
| NEAR | 2 / 99 / +32.6 | 2 / 26 / -0.1 | 2 / 26 / -0.5 | 2 / 4 / -0.2 | 2 / 10 / +5.5 |
| ONDO | 2 / 99 / +10.6 | 2 / 22 / -11.1 | 2 / 23 / +6.1 | 2 / 6 / +2.5 | 2 / 7 / +10.3 |
| SUI | 2 / 76 / -49.1 | 2 / 22 / +3.8 | 2 / 32 / +1.0 | 2 / 8 / -2.9 | 2 / 11 / -7.4 |
| TAO | 2 / 69 / -23.3 | 2 / 35 / +18.9 | 2 / 21 / +14.6 | 2 / 2 / -2.2 | 2 / 14 / -1.9 |
| TRX | 2 / 143 / -0.7 | 2 / 45 / -16.1 | 2 / 44 / -15.3 | 2 / 4 / -0.1 | 2 / 14 / -15.5 |
| XMR | - | 2 / 30 / +21.4 | - | - | - |
| XRP | - | 2 / 25 / +3.7 | - | - | - |
| ZEC | - | 2 / 31 / +39.8 | - | - | - |
| all | **20 / 847 / -141.9** | **32 / 466 / +159.4** | **20 / 311 / -54.4** | **20 / 51 / -12.2** | **20 / 108 / -43.3** |

018-05's 2026 windows lose in sum (-141.9 % over 20 coin-windows), yet its Sharpe rises a little (1.243 → 1.255): the
Sharpe is read on the book's daily returns across all coins, not on the windows' summed returns. 092-01's 2026
windows gain in sum (+159.4 %). (`books_before_after.py`, `per_coin.py` and their json in `runs/data_2026_16_coins/`.)

### Step 3, v8 and v16 measured again (portfolio coins, 3,864 days, 2016-2026)
| | Sharpe | Holding's Sharpe | Yearly | Worst fall | Calmar | At a 20 % worst fall: scale, yearly |
|---|---|---|---|---|---|---|
| v8 before | 2.079 | 1.064 | +22.33 % | 7.75 % | 2.882 | 2.691, +68.2 % |
| v8 after | 2.068 | 1.064 | +22.29 % | 7.96 % | 2.800 | 2.616, +65.8 % |
| v16 before | 2.006 | 1.064 | +24.19 % | 8.55 % | 2.830 | 2.427, +65.6 % |
| v16 after | 1.989 | 1.064 | +24.16 % | 8.52 % | 2.834 | 2.431, +65.6 % |
Both stay ready. The days measured do not change (the daily books already reached 2026); only the hour-level books'
2026 returns enter. The version folders were restored after the measure (not committed).

### Step 4, the tests, each alone
| Suite | Result |
|---|---|
| Cards (`pytest -q strategy_designer_v2/steps_cards`) | 371 passed, 2 skipped (8 min 12 s) |
| Bot (`cd trading-bot && pytest -q`) | 1,721 passed, 16 skipped, 75 deselected (3 min 51 s) |

### Outcomes
| # | Expected | Happened |
|---|---|---|
| 1 | 10 hourly files to 2026-11-17 23:00; 16 four-hour files to 2026-11-17 20:00 | yes |
| 2 | Other files and pre-2026 rows unchanged; coverage lines only added | yes: 84/84 files, 26/26 pre-2026 parts, +224/-0 lines |
| 3 | 0 days differ against the daily files | prices: yes, 0 days of 321 per coin; volume and trade count: 6 coin-days on 2 days differ (1 to 29 trades), from the two archive editions |
| 4 | The 5 records gain 2026 windows | yes: +20, +32, +20, +20, +20; the last book also gains the 9 coins of the earlier work (+153) |
| 5 | No verdict moves; measures move a little | yes; the last book moves more (Sharpe 0.941 → 0.771, Calmar now below the bar), the 9 coins included |
| 6 | A blocked host stops that part | no host blocked |
| 7 | No record longer than about 75 minutes | yes, the longest 66 min; the file extension itself reached the 2-hour task limit on its 10th coin, which was then run alone |

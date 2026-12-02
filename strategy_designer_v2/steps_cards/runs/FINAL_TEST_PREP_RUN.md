# Final test prep (2026-12-02): the final coins' missing hourly files, and a dry check of v8's final test (dates only)

(Branch `final-test-prep`. Measure: no backtest, no step 5 or 6, no price statistic on a final coin; the final coins'
files were fetched and their **dates** counted, as the workflow's own usable-window count does before any run.
`final_test.py` was not run; `orchestration/combine/final_tests/` was not written.)

## Purpose and expected outcomes
(As set by the designer's brief, 2026-12-02, before the work; this file was written after it.)

**Purpose:** make the one-time final test (step 12, the operator's act) complete before it is started: every v8
strategy must find its bar size's file on every final coin, and the test must not stop half-way (its record is
written first, so a stop uses the final group for nothing).

**Expected:** (1) the 1h and 4h files of XLM, DASH, FET and SHIB fetched as the others were, recorded in
`coverage.yaml`; (2) `final_test.refusal("v8")` returns None; (3) every v8 strategy has usable final windows, about as
many per coin as on the portfolio coins; anything that would leave the test incomplete is named.

## What happened (counts)
| Expected | Happened |
|---|---|
| 1. files fetched | **yes, 8 of 8.** Same archive as `DATA_COINS_RUN.md` (Kraken's full OHLCVT archive, 5 parts, dated 2026-11-11, 12,352 members); only the four `<COIN>USD_60.csv` members read by byte ranges (7.1 MB read, CRC32 checked); rows kept to 2025-12-31 23:00 UTC (where every other hourly file ends: `coverage.yaml`, "the pair's whole history to 2025-12-31"); `tools/ingest_kraken_archive.py --resolution 60 --assets XLM DASH FET SHIB` (its holdout guard passed), then `tools/derive_kraken_bars.py --hours 4`. No host refused. |
| 2. refusal | **None** (v8 ready, no mark, its 15 strategies in the register). |
| 3. usable windows | **every strategy has usable final windows (79 to 125 of 224)**, 0.95 to 0.98 of the portfolio coins' count per coin. **But two things would make the test incomplete** (below). |

| Coin | 1h rows | first hour | last hour | missing hours | 4h bars |
|---|---|---|---|---|---|
| XLM | 72,202 | 2017-01-17 20:00 | 2025-12-31 23:00 | 6,282 (8.0 %; the 177-day hole of 2017-18 is in it) | 18,349 |
| DASH | 72,082 | 2017-04-12 17:00 | 2025-12-31 23:00 | 4,365 (5.7 %) | 19,082 |
| FET | 30,466 | 2022-05-06 14:00 | 2025-12-31 23:00 | 1,584 (4.9 %) | 7,981 |
| SHIB | 35,791 | 2021-11-30 15:00 | 2025-12-31 23:00 | 26 (0.07 %) | 8,952 |

Every other file in `local_data/` kept its sha256 (all `*.csv` checked before and after); `coverage.yaml` gained 40
lines (8 entries), none changed or removed.

## Where the files are
The price files are **not** committed on `final-test-prep` (the brief). They are on the data branch
**`final-coins-data`**: one archive `final_coins_1h_4h.tar.gz` (9.8 MB: the 8 files, the `coverage.yaml` patch,
their sha256) and a README with the restore commands. `coverage.yaml`'s 40 lines are in the archive's patch, not
committed here either (they would announce files this branch does not hold).
**Note:** the brief said the price files are git-ignored; they are not: the 85 files of `local_data/` are tracked,
including the final coins' daily files and SOL, UNI, LINK's 1h and 4h. Committing the 8 files beside them would be
the repository's usual way; not done, by the brief (the operator's choice).

## Why this can't leak
Raw price files only: each row a finished UTC hour (4h: a block of finished hours, stamped at its opening), all before
2026; nothing reads them before the final test; the engine hands each bar's decision the rows up to that bar. The
ingest's own holdout guard checked them against the policy file; `local_data/holdout_sealed/` was not opened. The dry
check below read dates only (each file's days, the plans' configs for their warm-up).

## The dry check: windows of `research_2016.json` (32) each strategy can use
Counted with the workflow's own rule (`common_record.coin_windows`, i.e. `coins.usable` and `coins.left_out` with
`coins.plan_warmup` at the plan's bar, asked from the bot in the pinned venv), the plan found by step 9's
`find_plan`. Final: 7 coins x 32 = 224 coin-windows; portfolio: 25 x 32 = 800. The last two columns, for the 1h and
4h plans only, also drop a kept window whose **bar-size file** does not cover it (a hole of more than a day in the
1h or 4h file, or no such file): the rule reads the daily file only (see finding 2).

| # | strategy (run / short id) | bar | weight | warm-up days | XLM | SOL | DASH | UNI | LINK | FET | SHIB | final, kept by the rule (of 224) | per final coin | portfolio, kept (of 800) | per portfolio coin | final / portfolio per coin | with the bar file: final | with the bar file: portfolio |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | replay_night9_fallcalmwide_run / 077-01.b1 b1_choppy-agitated-width-graded-rebound_ | 1d | 0.3333 | 950 | 21 | 7 | 20 | 9 | 12 | 5 | 6 | 80 | 11.4 | 302 | 12.1 | 0.95 | same | same |
| 2 | night9_fallcalmfade_run / 074-01.b1.d2 d2_run-break-fade-steep-slide_1d | 1d | 0.2 | 122 | 25 | 14 | 27 | 16 | 19 | 11 | 13 | 125 | 17.9 | 457 | 18.3 | 0.98 | same | same |
| 3 | retest_weekend_run / 026-04 d2_heavy-weekend-falls-continue_1h | 1h | 0.2 | 121 | 25 | 14 | 27 | 16 | 19 | 11 | 13 | 125 | 17.9 | 458 | 18.3 | 0.97 | 111 | 289 |
| 4 | night6_yearlow_run / 031-01.g1.g1.g1.g3 g3_volatile-down-day-next-day-rebound_1d | 1d | 0.125 | 770 | 22 | 9 | 21 | 11 | 14 | 6 | 7 | 90 | 12.9 | 332 | 13.3 | 0.97 | same | same |
| 5 | replay_night9_chopmonth_run / 067-02.b1.b1.d3 d3_calm-choppy-month-rise-continues_1d | 1d | 0.1111 | 950 | 21 | 7 | 20 | 9 | 12 | 5 | 6 | 80 | 11.4 | 302 | 12.1 | 0.95 | same | same |
| 6 | brief_absorption_run / 030-03 d1_heavy-volume-bottom-close-rebound_1d | 1d | 0.1 | 122 | 25 | 14 | 27 | 16 | 19 | 11 | 13 | 125 | 17.9 | 457 | 18.3 | 0.98 | same | same |
| 7 | night11_riserun_run / 092-01.e1.e1.e1 e1_long-run-pause-continues_4h | 4h | 0.1 | 121 | 25 | 14 | 27 | 16 | 19 | 11 | 13 | 125 | 17.9 | 458 | 18.3 | 0.97 | 111 | 277 |
| 8 | night6_yearlow_run / 031-01.g1.g1.g2.g1.d1 d1_thursday-rise-into-weekend_1d | 1d | 0.1 | 122 | 25 | 14 | 27 | 16 | 19 | 11 | 13 | 125 | 17.9 | 457 | 18.3 | 0.98 | same | same |
| 9 | night6_yearlow_run / 031-01.g1 g1_weekly-gains-carry-into-saturday_1d | 1d | 0.1 | 122 | 25 | 14 | 27 | 16 | 19 | 11 | 13 | 125 | 17.9 | 457 | 18.3 | 0.98 | same | same |
| 10 | night7c_chopreversal_run / 032-01.b1.b1.e2.d1.d1.d2 d2_calm-chop-continuation-lean_1d | 1d | 0.1 | 228 | 25 | 13 | 26 | 15 | 18 | 11 | 12 | 120 | 17.1 | 439 | 17.6 | 0.98 | same | same |
| 11 | paying_rerun_run / 001-01 c1_high-rsi-trend-continuation_1d | 1d | 0.1 | 122 | 25 | 14 | 27 | 16 | 19 | 11 | 13 | 125 | 17.9 | 457 | 18.3 | 0.98 | same | same |
| 12 | paying_rerun_run / 018-05 b1_plunge-in-uptrend-rebounds_1h | 1h | 0.1 | 121 | 25 | 14 | 27 | 16 | 19 | 11 | 13 | 125 | 17.9 | 458 | 18.3 | 0.97 | 111 | 289 |
| 13 | retest_monday_run / 011-01 d1_weekend-reversal-in-rising-volatility | 1d | 0.1 | 122 | 25 | 14 | 27 | 16 | 19 | 11 | 13 | 125 | 17.9 | 457 | 18.3 | 0.98 | same | same |
| 14 | retest_monday_run / 011-01 b1_turbulent-weekend-fall-rebound_1d | 1d | 0.1 | 962 | 20 | 7 | 20 | 9 | 12 | 5 | 6 | 79 | 11.3 | 298 | 11.9 | 0.95 | same | same |
| 15 | retest_weekend_run / 026-03 d1_saturday-continuation-with-weekly-tre | 1h | 0.1 | 790 | 22 | 9 | 21 | 11 | 14 | 6 | 7 | 90 | 12.9 | 331 | 13.2 | 0.97 | 76 | 215 |

**Why windows are left out on the final coins** (the same three reasons for every strategy; numbers for a 122-day
warm-up, then for 950):
| Coin | first day (daily file) | the coin's first 90 days | warm-up longer than the history | a hole of more than a day |
|---|---|---|---|---|
| XLM | 2017-01-17 | w1-w4 | w5 (950: w5-w11) | w6 (122 days), w7 (46 days): the 2017-18 hole |
| SOL | 2021-06-17 | w1-w18 | none (950: w19-w25) | none |
| DASH | 2017-04-12 | w1-w5 | none (950: w6-w12) | none |
| UNI | 2020-10-15 | w1-w16 | none (950: w17-w23) | none |
| LINK | 2019-09-25 | w1-w12 | w13 (950: w13-w20) | none |
| FET | 2022-05-06 | w1-w20 | w21 (950: w21-w27) | none |
| SHIB | 2021-11-30 | w1-w19 | none (950: w20-w26) | none |

**No strategy has 0 usable final windows; none has far fewer than on the portfolio coins** (per coin, 0.95 to 0.98
of the portfolio's count). The long warm-ups (strategies 1, 5, 14: 950 to 962 days, the regime detector's year of
swings) leave FET and SHIB 5 or 6 windows each, SOL 7.

## Findings that would make the one-time final test incomplete
1. **Two of v8's strategies would stop the final test half-way.** `final_test.run_book` reads the plan at
   `03_test_plan/<run>/plans/<id>.md`; for the two `paying_rerun_run` books (no. 11, `001-01 ... c1_high-rsi-trend-continuation_1d`,
   and no. 12, `018-05 ... b1_plunge-in-uptrend-rebounds_1h`, weight 0.1 each) that file does not exist: that run
   reran other runs' plans (they are in `validation_run` and `night3_1h_run`; step 9 finds them with
   `common_record.find_plan`). `refusal("v8")` does not check it and returns None, so the record (the mark) would be
   written, books 1 to 10 run, then book 11 would raise FileNotFoundError: **the final group used, the test unfinished.**
   The fix, for the designer: `run_book` takes the plan from `common_record.find_plan` (one rule with step 9), and
   `refusal` refuses a version whose plans `find_plan` cannot find. Not changed here (cards' code, not asked).
2. **The hourly and 4-hour strategies (3, 7, 12, 15) have no bars in the windows of 2026 (w31, w32) on any coin.**
   Every 1h file ends 2025-12-31 (the archive's edition the hourly files were built from, kept to that day), and the
   4h files are derived from them. The usable-window rule reads the daily file only, so it counts w31 and w32 as
   usable; the engine would then refuse them ("not run", the dates not fetched): 14 final coin-windows per such
   strategy (125 to 111; strategy 15: 90 to 76). The same holds on the portfolio coins, so the final test and step 11
   stay comparable; but it is two counts for one fact (what `data_use.md` section 3 was built to avoid). On the
   portfolio coins, 9 coins have no hourly file at all (ALGO, ATOM, BCH, CRV, DOT, FIL, GRT, LDO, PEPE): the 1h/4h
   strategies' common records cover 16 of the 25 portfolio coins, while the final test covers all 7 final coins.
   To decide (designer): extend every hourly file into 2026 (`tools/extend_kraken_hourly.py`, archive quarters then
   public trades; the holdout policy decides how far), or leave as is and record it.
3. **The restore step is needed first:** a session that runs the final test must restore the archive of
   `final-coins-data` into `trading-bot/local_data/` (README there); without it, XLM, DASH, FET and SHIB give no bars
   for the 4 hourly/4h strategies (the rule counts them usable from the daily file).

The check is `runs/final_test_prep/dry_check.py` (run: `VENV_PYTHON -I dry_check.py VENV_PYTHON OUT.json`), its output `dry_check.json.gz` (every strategy x coin: windows kept, left out with the reason); the fetch, `fetch_members.py`.

## What is untested
- `final_test.py` itself (by the brief); no engine call on any final coin, so whether the engine accepts every kept
  window (e.g. holes inside an hour-level file, the hourly XLM 8 % missing hours) is not known until the test.
- The windows' measure on the portfolio coins was counted, not compared with step 9's records' own window counts.
- The new hourly files' prices were not compared with any other source (not read, by the brief).

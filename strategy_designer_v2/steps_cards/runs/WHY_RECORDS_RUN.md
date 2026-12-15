# Run: the held strategies' records with the engine's full output (for the why step)

Asked by the operator, 2026-12-14 ("do the change and re-run; split to as many sessions as you can").

## Purpose
The why step (`reasoning/why/card.md`) reads each decision part by part: the components, the market type the strategy
is limited to, the target from the sizing, the target after the holding period, the trade gate, the position. Only the
7-column chart copy of v8's 15 held strategies is on this machine; the engine's per-bar output (`bars.csv.gz`) stayed
on the machines that ran them. This run makes it again, unchanged, with one new column.

## The change to the bot (shared code; the operator's go, 2026-12-14)
`trading-bot/core/trading_bot.py`: `holding_target_allocation`, the target after the holding period and before the
risk gate, the gap tiers and the trade gate, recorded in `bars.csv` only when `min_holding_bars` is set. Test:
`tests/test_min_holding_bars.py::test_the_target_after_the_hold_is_recorded_only_with_a_holding_period`.

Proof (fixed inputs, before and after, file by file): 001-01 (no holding period), 032-01 and 092-01 (holding period),
BTC, windows w17 and w18.
| File | Result |
|---|---|
| `bars.csv.gz` | every existing column identical, in the same order; 001-01 has no new column; 032-01 and 092-01 have one more, `holding_target_allocation` (column 21 of 47) |
| `metrics.json`, `forecast_distribution.csv` | identical |
| `trades.json.gz` | content identical (the gzip header's time differs) |
| `manifest.json` | differs only by `git_sha` ("-dirty" during the proof), `created_utc`, `run_id` (allowed) |
| logs, the wrapper's summaries | differ by times (allowed) |
The bot's tests: 1849 passed, 8 skipped. What it changes elsewhere: one more column in the `bars.csv` of a strategy
with a holding period; the chart files read named columns and are unchanged.

## Method
`runs/why_records/why_records.py`: one held strategy (its register key), its plan and config unchanged, on the
portfolio group's coins over the 32 windows (step 9's runner, `common_record.backtest`, the data use's coin rule),
into a folder outside the committed records; then its chart file, compared line by line with the committed common
record's on the same coins (`proof.json`). Sessions: one per daily strategy, the 4h strategy in 2 shards, each hourly
strategy in 5 shards of 5 coins. Each session pushes its folder to its own branch `why-data/<shard>` (data only, never
merged); the designer fetches them into `reasoning/why/records/` (git ignores it).

Trial (designer, 2026-12-14): 092-01 on BTC and ZEC: 60 window files, all with the new column; chart file 43,783 lines,
identical; 3 min 18 s on 4 cores; 1.6 MB of `bars.csv.gz`.

## Expected outcomes (written before the run)
1. Every shard's chart file identical to the committed one (expected).
2. Some shard differs: a coin or window the data use now treats differently, or a change of the engine since the
   record was made; each difference read before the files are used.
3. A session fails (time, disk): its shard run again.

## Results (2026-12-14 23:12 to 2026-12-15 00:14 UTC)
19 strategies (v8's 15, and the 4 that v14, v21, v24 add), 38 parts: 33 in cloud sessions (each on its own data
branch `why-data/<part>`, data only, never merged), 5 on this machine (one daily strategy, two parts of hourly
strategies that waited for a free session, and the first trial). Parts took 4 to 32 minutes; the whole 62 minutes.
569 MB of full records, in `reasoning/why/records/` (git ignores it).

| Outcome | Parts | What |
|---|---|---|
| 1. Identical chart file | 32 | every part of 17 strategies; every bars file with a holding period carries the new column |
| 2. Differs, read | 6 | **001-01** (in v8): its committed record (commit 3b36226, 2026-12-05) was made before the fix of its RSI component (`FIX_RSIPULLBACK_HISTORY_RUN.md`: the RSI over a stated window of 141 bars); today's code drops each coin's first window (23 coin-windows, 2,799 rows, 1,828 in the explore half) and moves the values a little (forecast: 12,552 rows differ, median 0.04; return per window: median 0.23 points, max 9.7). **028-04** (in v21, v24, 5 parts): every committed line is unchanged; the new record has more coin-windows (the hourly files were extended after it was made: FIL, GRT, PEPE, AVAX/NEAR/SUI w31-w32 ...) |
| 3. A session failed | 0 | three waited for a free session (a limit on running sessions) and were started again |

What it means: v8's measures (the facts, the sizing) read 001-01's record from before its component's fix; the why
reads the new one. The difference is small on most days. The why reads each strategy only on the coin-days of the
frame that sets the size, so 028-04's extra coin-windows are left out. Both are findings for the operator; nothing in
v8's records was changed.

The data branches (38, `why-data/*`) stay until the operator says to delete them.

## 001-01's common record rerun (the operator's go, 2026-12-15)
`common_record.py` on its plan (`validation_run`), run `paying_rerun_run`, today's code (the RSI component's fix of
2026-12-04 included); the old record, verdict and check saved before (designer's scratchpad). 20 minutes.
| | Old record (2026-12-05) | New record |
|---|---|---|
| Coin-windows | 465 | 442 (each coin's first window: the RSI's 141-bar window) |
| Chart file | | byte-identical to this run's full record (`why-data/001-01-a1-c1`) |
| Step 5 | confirmed, main 0.00297, t 7.53 | confirmed, main 0.00272, t 7.03 |
| Step 6 | profitable enough, Sharpe 1.73, Calmar 1.88 | profitable enough, Sharpe 1.54, Calmar 1.58 |
| v8's sizing measured on today's records | worst fall at the factors 21.38 %, correlation factor 1.5633 (the portfolio file) | 21.69 %, 1.5764 |

The portfolio file (`trading-bot/portfolios/v8_24coins/portfolio.json`) is not changed: its size was measured on the
old record (portfolio creation's decision; a size measured again would be 0.40 / (2 x 21.69 %) = 0.922 instead of
0.9355). The facts and the why now read the same 001-01.

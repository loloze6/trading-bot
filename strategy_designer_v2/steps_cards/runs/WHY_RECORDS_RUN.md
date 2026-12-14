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

## Results
(after the run)

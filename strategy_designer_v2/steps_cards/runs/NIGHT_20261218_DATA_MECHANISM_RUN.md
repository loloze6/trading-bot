# Night of 2026-12-18, session C: the data mechanism (branch `night20261218-data-mechanism`)

## State (updated at each stage)
23:59 UTC. Done: (a) the review card `common/extra_series.md`, its checks and tests (commit below, this stage's).
Next: report (a) to "@parent" with the list for B; (b) live; (c) the list; (d) funding, trade count, then the next.

## The need (re-read at each stage)
**"Make the live trading (the portfolio and its coins) stronger: a higher yearly return at the accepted worst fall, on
years not used to choose."**

**This session's own need:** be sure the bot takes a new kind of data correctly, in backtest and live, before more data
is added; then take the sources one by one (history, quality, live source).

Brief: `runs/night_20261218/prompts/C_data_mechanism.md` on the working branch `ccr-6624e33e-aakrpv`; the night's
plan `runs/NIGHT_20261218_RUN.md` there. Scripts and outputs: `runs/night_20261218/data_mechanism/`. Times in UTC.

**Expected outcomes (written before the work, from the plan):** (1) the review card written with each claim tested,
the defects listed; (2) the live design for funding written so every series follows it; (3) the list of the 33 series,
ordered; (4) at least funding and the trade count taken through history, quality and live source. A defect that needs
the feed mechanism's code changed goes to B through "@parent", not built here.

## Stage (a): the review card (23:35 to 23:58)
**Written:** `common/extra_series.md` (business definition first: what "a strategy reads an extra series" means, five
conditions; then one table of 12 elements, each with what the bot does, whether it is right and standard, its test,
its defect and fix). **Checks** on the real files through the engine's own registration and join:
`VENV -I runs/night_20261218/data_mechanism/mechanism_checks.py` (`mechanism_checks.json`), `speed_memory.py`, two
engine runs per case by step 4's call (scratch). **Tests written** where none existed:
`trading-bot/tests/test_extra_series_review.py` (a new file, no existing code changed): the point-in-time cut test for
every feed read from outside (11 feeds; 10 pass, funding fails on one bar: D5), the four declarations of every feed,
and each defect as a strict xfail: **11 passed, 5 xfailed**.

**What holds (counts):** a faster series is summed or taken per its declared rule (funding: 4,341 of 4,344 hourly,
1,083 of 1,086 4-hour, 178 of 181 daily bars equal the file's rows inside the bar; the rest are Kraken's 3 missing
hours, held by the rule); a daily level on hourly bars is read 1 hour after its stamp (61 of 61); weekends carry the
last S&P close (364 of 364 right, 112 carried); the 1-day delay holds (59 of 59 daily, 1,410 of 1,410 hourly); each bar
reads its own bucket, never a row stamped at its close (167 of 168, 0); warm-up rows are read (114 of 114 component
values reproduced); an empty value makes the forecast empty and the bot holds (counted in `metrics.json`).

**The defects found:**
| # | Defect | Measured | Risk today |
|---|---|---|---|
| D1 | a per-coin feed with no rows for a coin takes the first coin's rows (`_premerge_aux_feeds`) | 5 of 5 bars of coin B got coin A's values | none (one coin per backtest); silent wrong values once a DataManager holds several coins (B's rework) |
| D3 | `bars.csv` rounds every column to 6 decimals | 1h funding: 136 of 2,880 values rounded to 0, 472 off by >10 %, median 4 % | a funding result on hourly bars cannot be audited |
| D4 | the manifest hashes the prices only | two feed files give the same `data_sha256` | a run on the stand-in and one on Kraken's export look alike |
| D2 | a rate past its file's last row carries the last bar's sum | 10 of 10 days after a cut carry the last day's funding | none in a backtest (coverage ends at the last row on 48 of 48 files); live, a late fetch |
| D5 | a rate row in force "until the next row": the stand-in's last 8-hour row counts 1 hour when the next is not there | 1 bar changes when the file is cut | history at a file's edge only |
| D6 | a daily count (the perpetual's flow, liquidations, open interest) refused on hourly bars | refused | those series cannot reach the 4 of 15 v8 strategies on 1h/4h |
| D7 | a count feed after its last row: repeated in a backtest, empty live | by reading | masked by the coverage |
Speed: one feed adds 23 % to a 1h run (12.1 to 14.9 s), three add 71 %; memory unchanged (996 MB).

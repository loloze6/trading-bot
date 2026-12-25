# Work 19, part C: notes of the run (2026-12-25)
Expected turns: `expected_C.md`. Answers: `C.csv`. How: `make.py` (its header holds the light copy's recipe).

**For topic 82, the engine and git (measured on 4 cores, 16 GB):** the engine asks `git status` once per process (`trading-bot/reporting/run_artifact.py`, `run_git_sha`). In a full copy (1,870,384 files, 1,789,127 under `04_backtest`) one call takes about 10 s and 630 MB; with several at once the kernel killed 11 of them. In a copy without `04_backtest`'s records: 0.5 s.
Two windows of a daily record that end in the same second share a folder (named by the second), and step 4 then makes the coin again one process a window, so one `git status` a window: 12 s a window instead of 0.6. Daily records, by batch: full copy, 6 side by side, 24 min (4 a record); light copy, 4 side by side, about 9 min (a little over 2 a record).

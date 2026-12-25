# Work 19, part C: notes of the run (2026-12-25)
Expected turns: `expected_C.md`. Answers: `C.csv`. How: `make.py` (its header holds the light copy's recipe).

**For topic 82, the engine and git (measured on 4 cores, 16 GB):** the engine asks `git status` once per process (`trading-bot/reporting/run_artifact.py`, `run_git_sha`). In a full copy (1,870,384 files, 1,789,127 under `04_backtest`) one call takes about 10 s and 630 MB; with several at once the kernel killed 11 of them. In a copy without `04_backtest`'s records: 0.5 s.
Two windows of a daily record that end in the same second share a folder (named by the second), and step 4 then makes the coin again one process a window, so one `git status` a window: 12 s a window instead of 0.6. Daily records, by batch: full copy, 6 side by side: 5 records in 24.7 min, the 6th in 41; light copy, 4 side by side: 4 records in 18 min, so 4.5 min a record. (Corrected: I first wrote "a little over 2 min", from the first record out alone.) No faster a record so far: with 4 side by side some coins still end two windows in one second and are made again one window at a time. The light copy's sure gain is memory, which leaves room for more side by side: 8 is tried next.

## Result (25 Dec, 13:25 Paris): 25 of 25 made again, one answer turns
- The title of commit e70f05f4095 ("no answer turns") is wrong: it was written before the last result was read.
- The one that turns: 013-01 nearness-to-high-more-coins, 1h (149 of 395 windows were missing). Step 5 stays confirmed (t 5.43 > 6.55); step 6 goes from profitable enough to not: Calmar 1.38 > 0.69 for a line of 0.75, Sharpe 1.38 > 0.92.
- Why is not measured. The engine's default costs on nine coins (finding 79) may be enough; to be read at measured costs.
- Same days: closes, positions and values identical on all 714,440 bars; the forecast differs on 65 (LTCUSD, 1 to 3 September 2017, position 0), so it does not cause the turn.
- Against `expected_C.md`: group 1 expected 1 to 3 turns at step 5 and 1 or 2 at step 6, got none; group 2 hourly and 4h expected none, got one.

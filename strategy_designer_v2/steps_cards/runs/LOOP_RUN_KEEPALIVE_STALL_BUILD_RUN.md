# A loop run's session keeps its machine awake, and a run that stalls stops (2026-12-04; build record)

Asked by the designer's session on the operator's go (2026-12-04: changes 1 and 3; change 2, a resumable step 4, not
chosen; topic 60). Branch `loop-run-keepalive-stall` (from `ccr-6624e33e-aakrpv`), pinned venv `/home/user/venv`. No
model call, no backtest, nothing in `trading-bot/`, no campaign started, the sealed holdout never opened.

## Purpose, and the outcomes expected (written before the build)
r09 (loop20261203b, 2026-12-04): its container restarted about every 20 minutes while the session was idle, killing
its detached loop; the session restarted it at each wake; no idea finished after 14:44 UTC; about 95 USD of session for
14.41 USD of research. Keep the machine awake while the loop works, and stop a run whose restarts bring nothing.
| # | Outcome | Next |
|---|---|---|
| K1 | the prompt starts the loop and the push as tracked tasks, restarts with a recorded restart, stops on 3 stalls; `done --stalled`; the conductor merges and reports a stalled run; both dry campaigns' journals byte for byte as before | ready for tomorrow's campaign |
| K2 | a dry journal changes, or a test of the existing rules fails | fix before anything else |
Expected: K1.

## Business definitions (card, "The words"; rule 13)
- **A finished idea:** a row in `run_idea`'s table (the turn's result; the loop's own reading of "finished"). The
  loop's journal has the turn lines but no result on them, so the row is read: a difference from the brief's wording
  ("a new turn line with a result"), named here.
- **A restart:** the session starts `loop.py` again because its loop task ended with no stop line (2-hour limit, or
  death). Recorded by `conductor.py restart` on the run's branch (`<campaign>/restarts/<run>.jsonl`).
- **A stall:** a restart with no new finished idea since the previous restart (since the launch, for the first).
  **Stalled:** 3 in a row; the session stops the run with `done --stalled`.

## What was built
| Where | What |
|---|---|
| `conductor.py`, `session_prompt` | tracked background tasks (Bash `run_in_background`, timeout 7200000), never detached; no `send_later` wake; on the loop task's end with no stop line: `restart`, then `loop.py` again, or the stalled stop |
| `conductor.py restart` (new) | records the restart with the finished ideas (rows, latest end time); prints `stall`, `stalls_in_a_row`, `stalled` (3); commits its folder (rule 10) |
| `conductor.py done --stalled` (new flag) | the done mark says `stalled: true`; the spend: the stop line's, else the loop journal's last `spent_before` (also fixes: a run stopped by hand recorded no spend) |
| `tick`, `status`, `record` | a stalled run is merged like a finished one; `tick` prints a `report` action with `run` once (until `record --run R reported`), and its state lists `stalled`; `status`'s row says `stalled: true`; a run's `reported` line does not count as the stop's |
| `card.md` | words (a finished idea, a restart, a stall), rule 9 amended, rule 13, the prompt and why (r09), the limit |
| topic 60 | the decision row |

## Proof
- Cards' tests on the pinned venv: **368 passed, 2 skipped** (research_loop: 24, of which 4 new or rewritten: the
  prompt's text; 3 stalls in a row and a non-stall that restarts the count; `done --stalled` and both spends; a
  stalled run merged and reported once, and its report not taken for a stop's).
- The dry campaigns (`research_loop_build/dry_campaign_expected.jsonl`, `loop_alternating_variety_build/
  dry_campaign_alternate_expected.jsonl`): **byte for byte unchanged**. The prompt's text is not recorded in the
  journal (a launch line holds run, target, budget), so the prompt change leaves no difference there; the difference is
  in the `session_prompt` that `tick` prints, checked by its own test.
- On r09's real files (read only): 10 finished ideas, the last at 14:44 UTC; 29 resumed starts, the first three after
  it at 15:03, 15:25, 15:48 UTC. The rule stops it at the third: 15:48 UTC, against the hand stop near 20:20 UTC
  (about 4.5 hours, 12 wakes, less). Its done spend would read 14.41 USD (the journal's last `spent_before`).
  Approximation: r09's restarts are read from its "resumed" lines (each start of `loop.py` on an unfinished idea).

## Untested, and the limit
- No real session was run with the new prompt: that a session with a running tracked task is not restarted as idle
  was observed in the designer's session, not guaranteed. If a container restarts all the same and the session is not
  notified, the run holds its slot (rule 9) and `status` shows its last commit.
- A tracked task's 2-hour limit ends a long loop task; it is then a restart (resumed from files). A long run whose
  turns take more than 2 hours each would count a stall per limit: 3 in a row stop it after about 6 hours with no idea
  finished.

## Reading
K1.

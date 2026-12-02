# The research loop (2026-12-02): build and proof (`orchestration/research_loop/`; topic 60, E23)

## Purpose (written before the build)
Build what topic 60 decided, without launching it: the conductor's card, the failed-tries rule in the direction (the
one rule for any `--target-box auto`), the deterministic helper `conductor.py`, and its tests. The scheduled task, the
real runs and any change to the cloud environment stay the operator's acts after review.

## Expected outcomes (written before the build)
| # | Expected | |
|---|---|---|
| E1 | the cards' tests all pass on the pinned venv, the new ones included | |
| E2 | a dry campaign (`start`, then ticks on a scripted history of fake runs) gives the expected journal, line for line | |
| E3 | `--target-box auto` on today's v8 with no failed try gives the box it gave before (falling calm, short) | |
| E4 | with today's counts of tried ideas, `auto` gives another box when falling calm short has many failed tries | |

## What was built
| File | What |
|---|---|
| `orchestration/research_loop/card.md` | the function's card (pushed before any code): words, rules, the split of work, both session prompts ready to paste, preconditions, decisions, open points |
| `orchestration/research_loop/helper/conductor.py` | `start`, `tick`, `record`, `done`, `status`, `stop`, `resume`; state from the journal and git only |
| `orchestration/research_loop/helper/test_conductor.py` | 12 tests on hand-made campaigns in temporary git repositories |
| `common/direction.md`, `common/target_box.py` | "The failed tries": score / (1 + failed tries), read when a box is chosen; `failed_tries`, `ranking`, `ranked_boxes`; `start` (auto) uses it; the kinds only when the ranking keeps the analysis's box |
| `common/test_target_box.py` | 6 new tests; the fake analysis now has a table (the box comes from the ranking of its table) |
| `runs/research_loop_build/` | `v8_ranking.py` and its output; `dry_campaign_expected.jsonl` (the dry campaign's expected journal, read by the test) |

## Reading
**E1, the tests.** Cards' suite on the pinned venv: see "Tests" below. The research loop's 12 and the target box's 18
pass.

**E2, the dry campaign** (`test_conductor.py`, `dry_campaign`: 2 slots, 30 USD per run, 100 USD a day, stop count 2;
the journal: `research_loop_build/dry_campaign_expected.jsonl`, 32 lines). Read line by line against the script:
| Moment (UTC) | What the journal says | Expected by the script |
|---|---|---|
| 12-03 08:00 | r01 rising agitated short, r02 choppy calm short (2 slots, 2 distinct boxes) | yes |
| 12:00 | r02 finished first: merged first; no launch in that tick | yes |
| 13:00 | merged, strategies changed (+c); r03 on choppy calm (r01 holds rising agitated) | yes |
| 15:00-16:00 | r01 merged, unchanged (streak 1); a third launch would make 120 > 100 USD: pause, said once | yes |
| 12-04 01:00 | the next UTC day: r04 on rising agitated | yes |
| 04:00 | r03 merged, a new version (v10) with the same strategies: streak 2, stop, report, reported | yes |
| 07:00-08:00 | r04 still merged after the stop; then nothing held, nothing due | yes |
The test reruns the script and compares the journal byte for byte with that file. **Met.**

The other tests (each a hand-made campaign): free slots get distinct boxes from the ranking above 0; a held slot's box
is skipped and frees at its merge; no box left leaves a slot free; merges one at a time in finishing order, printed
again (not decided twice) until recorded; the day's budget pauses until the next UTC day; the stop count stops
launches, reports once, merges go on; a changed merge restarts the count; a run started by hand (its done mark even in
the campaign's folder, merged by hand) is never touched, and `record` refuses it; a dead conductor: a launch whose
branch exists is recorded as found, one without is printed again identical, a merge decided and not recorded is
printed again; a failed merge stops merges and launches until `resume`; `start` requires the daily budget.

**E3 and E4, `auto` on today's v8** (`research_loop_build/v8_ranking.txt`; 1 s to read the tried ideas):
| Rank | Box | Money left | Failed tries | Divided |
|---|---|---|---|---|
| 1 | rising agitated, short | +18.89 | 0 | +18.89 |
| 2 | choppy calm, short | +14.31 | 0 | +14.31 |
| 3 | rising calm, short | +6.48 | 0 | +6.48 |
| 4 | falling calm, short | +37.64 | 17 | +2.09 |
| 5 | choppy agitated, short | +8.56 | 20 | +0.41 |
| 6 | falling agitated, short | +0.44 | 26 | +0.02 |
| 7 to 12 | the six others | 0 or less | | 0 or less |
- **E3 met:** with no failed try the ranking is the money's order: falling calm, short, the box v8's analysis gives
  (also a test: `test_with_no_failed_try_the_ranking_is_the_money_s_order`). The v8 analysis rerun here reproduced
  its `direction.json` byte for byte (52 s), so the table read is today's.
- **E4 met:** with today's counts, `auto` gives **rising agitated, short** (no failed try; 18.89); falling calm short
  falls to 4th (17 tried there, none a candidate). A conductor with 4 free slots would give rising agitated short,
  choppy calm short, rising calm short and falling calm short. `auto`'s run gets no kinds (they are the analysis's for
  falling calm short), said in `kinds_from`.

**Tests.** The cards' whole suite on the pinned venv: (filled below after the run).

## Step back
- What it shows: the loop's decisions are mechanical and replayable from files; the failed-tries rule moves the target
  off a box tried 17 times without a candidate, as decided.
- **Precondition 2 is a blocker for an automatic merge** (the designer's note of 2026-12-02): in a fresh container
  `ideas_similarities_check --all` stops at the 24 confirmed hourly books without bars, chart file or committed returns,
  so `night_merge` stops before `update.py`, and the conductor would stop the campaign at its first merge (rule 3).
  Not built around: the operator's choice (commit those books' returns, or another rule for them).
- One change a practitioner would make next: settle precondition 2, then one supervised round by hand on this design
  (topic 60's plan), with the conductor's `tick` run by hand to compare its decisions with the designer's.

## Untested
- A real campaign: no real session started, no scheduled task, no real `night_merge` from the conductor (git merge
  stands in for it in the tests), no real push or fetch (the tests' repositories have no origin; `fetch` is skipped).
- The session prompts were not run by a session.
- `status`'s last-commit times on real branches; the CLI end to end (the functions are tested; the CLI was run for its
  refusals and its defaults read v8: 15 strategies, the ranking above).
- How long a merge takes in the conductor session (topic 60: about an hour of register rebuild).

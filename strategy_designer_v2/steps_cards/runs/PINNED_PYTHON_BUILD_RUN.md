# PINNED_PYTHON_BUILD (2026-12-02): does a step's result still depend on which Python started it? (written before the build's proof)

**The designer (2026-12-02):** build E16 on branch `pinned-python` (from `ccr-6624e33e-aakrpv`): every step's code runs
on the pinned environment, always, whoever starts it; one standard mechanism, applied everywhere, with a test and a proof
on a fixed input. No model call; `trading-bot/` and `strategy-research/` untouched.

## Purpose
One question: **after this build, can a step's code still run on a Python whose packages differ from the pinned ones?**
Why: the replay (`REPLAY_FOLLOWUP_RUN.md`) ran step 6 under the container's system Python (pandas 3.0.5): 78 books read
paying, 74 true. The orchestrators gave the venv to the engine (`--python`) and ran the steps' own code with whatever
started them (`sys.executable`).

## The current state (measured before the build)
| Who starts the steps' own code | With | Places |
|---|---|---|
| `run_idea` (steps 3, 5, 6, chart files, the similarity check, 7, the common record, the unseen test, the portfolio update) | `sys.executable` | `run_idea.call` |
| `loop` (the components step, `run_idea`), `run_brief` (`loop`) | `sys.executable` | `loop.py` lines 72 and 228, `run_brief.py` line 168 |
| `common_record` (steps 5, 6), `unseen_test` (steps 5, 6) | `sys.executable` | their `call` |
| `forward_record`, `combine/final_test` (the chart files) | `sys.executable` | one call each |
| `combine/update.py` (the portfolio's analysis) | `sys.executable` | line 291 (`night_merge` starts `update.py` with `--python`) |
| a person (any helper by hand, `CLAUDE.md`'s commands: `python3 ...`) | the system Python | 32 helpers with a `__main__` block |
| the one-off scripts of `topics/` and `runs/` (11 found) | `sys.executable` | records of past work |
The engine, step 5's program, step 7's explorations, the components' checks and `night_merge`'s calls: already `--python`.
Nothing checked the versions anywhere.

## The mechanism chosen (`common/pinned_environment.md`, `common/pinned.py`)
Every helper's `__main__` block calls `pinned.ensure()` first. The pinned environment is defined by the versions of
`trading-bot/requirements.txt` (every `name==version` line), not by a path. On it: nothing changes. On another
interpreter: if the command gives `--python VENV_PYTHON`, the same command starts again under it (`os.execv`), so every
step started with `sys.executable` runs on the venv too; otherwise it refuses (exit 1), naming each package that differs.
Why the simplest: one function, the same three lines in 32 helpers; it covers a step started by hand, by an orchestrator,
by a one-off script, or by a future helper, with no caller to fix; the orchestrators' commands stay as typed. Weighed
and not chosen: passing `--python` to each step at a dozen call sites (a step by hand still runs anywhere); a re-start
in the orchestrators only (the steps by hand uncovered).

**Every place changed:** 32 helpers (steps 1 to 7: 11; `common/`: 3; `components`: 1; `orchestration/`: 16; the run
viewer: 1), each its `__main__` block (3 lines) and, for a helper with no `--python`, its usage line (`python3` →
`VENV_PYTHON`, 25 files); 11 cards (a line in "How to call it"); `CLAUDE.md` (the `select_next` command, typed with
`VENV_PYTHON`, and two lines under the commands: **the only command whose typing changes**; `run_idea`, `loop`, `run_brief`
stay `python3 ... --python VENV_PYTHON`). The 11 one-off scripts of `topics/` and `runs/`: not changed (the steps they
start check themselves). `trading-bot/`, `strategy-research/`: not touched.

## Expected outcomes (before the proof)
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| P1 | The rule holds | (a) the cards' tests pass on the venv, the new test among them; (b) on a fixed input whose step 6 differs under pandas 3.0.5, a step started with `python3` refuses and writes nothing, and `run_idea` started with `python3 ... --python VENV` gives the pinned files, byte for byte; (c) no stored output changes | E16 done |
| P2 | A path escapes | a step's file under `python3` equal to the pandas 3.0.5 one | the mechanism misses a call site: name it |
| P3 | What runs today changes | a test fails, or a file of the fixed run differs other than times and paths | the check changes behaviour: find why |

## The fixed input
035-01 (`replay_night7_chopreversal_run`, stored: Sharpe 1.294 / Calmar 1.468 pinned, 1.354 / 1.639 under pandas 3.0.5)
**cannot be rerun here**: its windows' bars (`w*/bars.csv.gz`) are not in git (`04_backtest/.gitignore`) and this
container has no price data. So the proof uses a fixed run, `pinned_proof_run` (`pinned_python_build/make_fixed_run.py`):
035-01's stored idea, brief, plan, config and verdict, with a hand-made record of the same shape (two coins, three
windows of 63 daily bars, the regime's days uneven between the coins: window 2, BTC 10 days, ETH 63, as 035-01's
window 21), seed fixed. To have a step 6 that still differs under pandas 3.0.5, it runs in scratch worktrees of the
commit before step 6's fix (`e5770f99362^`): **old** (as it was), **new** (the same + this build), **cur** (this branch).
Every step 7 line set inactive there (no model call); steps 3, 4, 5 stored, so `run_idea` runs step 6.

## Reading (2026-12-02, about 18:00 Paris)
**Outcome: P1.**

(a) **The cards' tests on the pinned venv (pandas 2.3.3, Python 3.13): 306 passed** (298 before + 8 new,
`common/test_pinned.py`: the pins read; on the pinned environment it returns; elsewhere without `--python` it refuses and
names what differs; with `--python` it starts the same command under it; `--python` naming the same interpreter refuses
instead of looping; every helper's `__main__` block makes the check first (32 found); step 6 started on another
environment exits 1 and writes nothing; `run_idea` started on another environment runs again under `--python`, same
arguments). The new test file also passes under the system Python (8 of 8).

(b) **Step 6 on the fixed run, started deliberately with the system `python3`** (`pinned_python_build/proof_b.txt`):
| Worktree | Started how | Exit | Sharpe / Calmar / lowest Sharpe one window out | Against the reference |
|---|---|---|---|---|
| reference: old, venv, step 6 by hand | | 0 | 3.894 / 14.159 / 2.875 | |
| old | `python3` step 6 by hand | 0 | **4.671 / 16.438 / 3.544** | result.json, check.md DIFFER (the fault) |
| old | `python3 run_idea.py ... --python VENV` (as `CLAUDE.md` writes it) | 0 | **4.671 / 16.438 / 3.544** | DIFFER: the replay's path |
| new | `python3` step 6 by hand | **1** (refused: the packages named) | no file, no folder | |
| new | `python3 run_idea.py ... --python VENV` | 0 | 3.894 / 14.159 / 2.875 | **identical** |
| cur | `python3` step 6 by hand | **1** | no file, no folder | |
| cur | `python3 run_idea.py ... --python VENV` | 0 | 3.894 / 14.159 / 2.875 | **identical** |
File by file (`pinned_python_build/proof_b_files.txt`): every file the fixed run holds after `run_idea`, old started
with the venv against new and cur started with `python3 ... --python VENV`: 30 files, 15 identical in bytes in each; the
15 others are the allowed differences, each checked: 12 gzip inputs rewritten by the generator (gzip's header time;
contents identical), the journal and the table (times and durations only), the chart files' log (they fail on the
hand-made record in all three, the same error; the path and a line number differ). Step 6's files: identical.

(c) **Outputs already stored:** none rewritten. The build's diff touches only helpers' `__main__` blocks and usage
lines, cards, `CLAUDE.md`, the new definition, its code, its test and this run's files: 0 files under a run's output
folders. The check decides only whether a helper runs; a helper that runs computes as before ((a): every test unchanged;
(b): identical files). A result made earlier under another interpreter stays as stored (the replay's: corrected by its
own run).

## Step back
- The fault class is closed at its source for the steps: whoever starts a helper, its code runs on the pinned versions
  or does not run. The replay's path (`python3 ... --python VENV`) now gives the pinned result without anyone changing
  how they type it.
- What a practitioner would do next: nothing more on this; a lockfile of the whole environment (Python included) only if
  a difference ever shows outside the pinned packages.

## Untested, not covered
- **035-01 itself**: not rerun (its bars are not here); the fixed run stands in for it, same shape, hand-made prices.
- **Python's version** is not pinned by `requirements.txt` (here 3.13); packages installed beside the pins: not checked.
- **A Python lacking a package a helper imports at its top** fails at that import, before the check (as before this
  build); it never runs the step's code.
- `loop`, `run_brief`, `common_record`, `unseen_test`, `night_merge`, `combine` started on another interpreter: covered by
  the same three lines and the structural test, not run end to end (they need a model, the engine or price data).
- The chart files on a hand-made record: they fail in every variant (no price data), so their output is not compared.
- The operator's machine (macOS): not run there; `os.execv` is POSIX, as `CLAUDE.md`'s commands are.

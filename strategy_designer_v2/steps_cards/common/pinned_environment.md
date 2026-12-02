# The pinned environment: every step runs on it, whoever starts it

(Shared definition, `../HOW_WE_DESIGN_A_CARD.md`. **In force 2026-12-02** (next steps E16, `runs/PINNED_PYTHON_BUILD_RUN.md`).
The code: `pinned.py`, called first in every helper; its tests: `test_pinned.py`.)

## Business objective, one question
**Does a result depend only on the idea, the data and the workflow's code, never on which Python happened to run it?**
Why: the replay (2026-12-01, `runs/REPLAY_FOLLOWUP_RUN.md`) ran step 6 under the container's system Python (pandas
3.0.5), not the project's (pandas 2.3.3): on the days of a regime the join lost days, and 78 books read paying where
74 were true (035-01: Sharpe 1.354 / Calmar 1.639 in place of 1.294 / 1.468). Nothing stopped it: the orchestrators
gave the venv to the engine (`--python`) but ran the steps' own code with whatever interpreter started them.

## The words
| Word | Meaning |
|---|---|
| The pinned environment | a Python whose installed packages are at the versions `trading-bot/requirements.txt` pins, every `name==version` line of it (the venv of `CLAUDE.md`, `VENV_PYTHON`). Defined by the versions, not by a path: any interpreter carrying them is it |
| A helper | a script of the cards a person or another helper starts: every `.py` of `steps_cards/` with a `__main__` block, the tests and the one-off scripts of `topics/` and `runs/` apart |
| Another interpreter | any Python not carrying the pinned versions (the system `python3` of a container: pandas 3.0.5; a Mac's Python with no pandas) |

## The rule
1. **Every helper checks, before anything else, that it runs on the pinned environment** (`pinned.ensure()`, the first
   call of its `__main__` block; nothing is read or written before it).
2. On the pinned environment it goes on, unchanged.
3. On another interpreter, **when the command gives `--python VENV_PYTHON`**, the helper starts the very same command
   again under that interpreter (same arguments, same process: `os.execv`). Everything it then starts with its own
   interpreter (`sys.executable`: steps 3, 5, 6, 7, the chart files, the unseen test, the common record, the
   portfolio's analysis) runs on the pinned environment too, and checks it again.
4. Otherwise (no `--python`, or `--python` naming an interpreter that is not the pinned environment either) **it refuses**
   (exit code 1) and names each package that differs, e.g. `pandas 3.0.5 (pinned 2.3.3)`.

Why this one mechanism, and the simplest:
- **One place, one rule.** The check is one function in `common/`, the same three lines in every helper (32 today). A step started
  by hand, by an orchestrator, by a one-off script of `topics/` or `runs/`, or by a future helper meets the same check;
  no caller has to remember to pass the right interpreter.
- **The commands stay as typed.** The orchestrators of `CLAUDE.md` (`run_idea`, `loop`, `run_brief`) are started with
  `python3 ... --python VENV_PYTHON`; they now start again on the venv by themselves. Only a helper that takes no
  `--python` (`select_next`, `combine`, `update.py`, step 6 by hand) must be started with `VENV_PYTHON`.
- **Defined by the versions, not by a path.** A path proves nothing (a venv's `python` is often a link to the system's);
  the versions are what changed the result.
- The alternatives weighed: every orchestrator passing `--python` to each step it starts (a dozen call sites, and a step
  started by hand still runs anywhere); a re-start only in the orchestrators (the steps by hand uncovered).

## What it does not cover (said, not built)
- **Python's own version.** `requirements.txt` pins packages, not Python (the venv here: 3.13); two venvs with the same
  packages on two Python versions both pass.
- **Packages not pinned** (installed beside the pins): not checked.
- The one-off scripts of `topics/` and `runs/` (records of past work) are not changed: when one starts a step, the step
  checks itself.
- The engine (`trading-bot/`) is started by the steps with `--python`, as before; its own code is not touched.

## Outputs already stored
Not rewritten. The check only decides whether a helper runs; a helper that runs computes what it computed before. A
result made before 2026-12-02 under another interpreter stays as stored (the replay's: corrected by its own run).

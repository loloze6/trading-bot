# CLAUDE.md

## What this repository is
A research workflow that looks for trading ideas that are real and pay, and tests them on the bot's own backtest.
Nothing here trades live yet: the bot (`trading-bot/`) runs the portfolio in paper mode on its host
(`deploy/trading_bot/`, whose service never sends a real order); the path to live trading is `live_preparation/`.

| Folder | What it is | Status |
|---|---|---|
| `strategy_designer_v2/steps_cards/` | **The research workflow.** One card per step, the functions that chain them and build the portfolio, the reasoning layer, the runs' records, the topics | current: start here |
| `trading-bot/` | The bot and its backtest engine; the components the cards' configs use; `backtest/` (the wrapper that runs the engine window by window, the folds, the holdout guard, the venue and costs) and their settings in `config/` | shared |
| `strategy-research/` | The earlier research campaign, kept as reading material (its briefs, findings and results can feed ideas). Its code no longer runs since its backtest tools moved to `trading-bot/backtest/` (2026-11-16); its last runnable state is commit `c534774`. Still live inside it: the Kraken recorder (`tools/recorder/`), the holdout-date check (`tools/holdout_date_gate.sh`, run by CI), and files the bot's backtest and CI read (`config/campaign_config.yaml`, `workflow_artifacts/schemas/`, `config/holdout_gate_exemptions.txt`, `config/requirements-mac.txt`) | reading material; not the current workflow |

Also at the root: `deploy/kraken_recorder/` (records market data from Kraken), `deploy/trading_bot/` (the live bot's
host: service, install, health check, `status`), `.github/workflows/tests.yml` (CI), `run_tests.py` (runs the bot's, the
recorder's and the cards' test suites), `live_preparation/` (the path from a portfolio that passed its final test to live trading: one card per stage, `00_plan.md` first), and `archive/` (history: the earlier session log and guided tour; read-only, do not follow
its conventions or write to it).

## The workflow, in one paragraph
Step 1 writes a brief, step 2 turns it into ideas, step 3 writes a test plan, step 4 runs the backtest, step 5 says
whether the idea is real, step 6 whether its book pays, and the step 7 lines read the result and propose the next
ideas. `orchestration/` chains them: `run_idea` (one idea through steps 3 to 7), `select_next` (which idea next: by
group, then by one score), `loop` (run_idea on the next idea until stopped), `run_brief` (a brief's ideas, then the
loop). `unseen_test` (called by `run_idea`) reruns a confirmed and profitable idea, unchanged, on the dates no fold
covers. `ideas_similarities_check` (called by `run_idea` for every confirmed idea) compares a book with the held books and holding:
its nearest relative, how much that book explains, who acts first, what is left. The `components` step answers the
measures step 3 lacked (exists, built, cannot build); `loop` calls it and its builds unblock ideas. The portfolio:
`common_record` (step 9, an idea on the common windows and coins), `combine` (the portfolio's versions and the final
test), `portfolio_analysis` (where a version earns and lacks); `research_loop` runs loops in parallel and `night_merge`
merges their branches. The reasoning layer (`steps_cards/reasoning/`, its `README.md`) says why the portfolio loses
money and what a new strategy must do (facts, why, need, direction); a research run started with `run_brief --need C`
has each of its ideas judged against that need (`reasoning/check/`). Read first: `steps_cards/HOW_WE_DESIGN_A_CARD.md`, then the
card of the step or function at hand, then `steps_cards/common/` (shared definitions and the code they share). The
runs' records are in `steps_cards/runs/` (`INDEX.md`); `steps_cards/run_viewer/` draws them. Improvements, open and decided,
are topic cards in `steps_cards/topics/` (`NEXT_STEPS.md` lists them with the plan; a decision is recorded in the card with its reason).

## Commands
```
python3 strategy_designer_v2/steps_cards/orchestration/run_idea/helper/run_idea.py IDEA_FILE --run NAME_run --python VENV_PYTHON
python3 strategy_designer_v2/steps_cards/orchestration/loop/helper/loop.py --run NAME_run --python VENV_PYTHON [IDEA_FILE] [--budget USD]
VENV_PYTHON strategy_designer_v2/steps_cards/orchestration/select_next/helper/select_next.py --run NAME_run
VENV_PYTHON -m pytest -q strategy_designer_v2/steps_cards     # the cards' tests
cd trading-bot && VENV_PYTHON -m pytest -q                   # the bot's tests (from its folder: 0 fail; 6 fail from the root, 2026-12-18)
```
`VENV_PYTHON` is a virtual environment with `trading-bot/requirements.txt`. Every helper runs only on it
(`steps_cards/common/pinned_environment.md`): started with `python3 ... --python VENV_PYTHON` it starts again on the
venv; a helper with no `--python` (`select_next`, `combine`, a step by hand) is started with `VENV_PYTHON`, or refuses. Each step's card says how to call its helper.

## Hard rules
- **No secrets, no venvs in git.** If you see a key, stop and tell the operator; never echo it.
- **No lookahead.** A bar's decision uses only data timestamped at or before that bar's close. Every new feature,
  data source or change to how data is read carries a short "why this can't leak" note.
- **No trial ledger.** Do not write to any ledger. A run's own files are its record.
- **Shared code needs the operator's go.** A change to `trading-bot/` or `strategy-research/` reaches the
  campaign too. Before it is merged: proof that what runs today gives the same files (a rerun on fixed inputs,
  compared file by file, the allowed differences named), and what it changes elsewhere. Standing go (operator,
  2026-11-17): a component the `components` step builds, its standard checks and its proof passed, may be added on the
  working branch; merging it into master stays the operator's go, with its build record (`components/builds/`).
- **Never merge into the working branch while a loop runs on it, except through the loop's conductor:** a finished
  run, or a branch the operator approved (`conductor.py approve`, `orchestration/research_loop/card.md` rule 11;
  the operator, 2026-12-04).

## How we work (the operator's rules)
**Business first, then simple**
- Start from the business objective and the business definition (what the thing is, in plain words); fields, formulas
  and code come after, and are checked against them. When a question comes up, go back to the definition.
- Define a notion in the shared definitions (`steps_cards/common/`) before a rule or a formula uses it.
- Start with the simplest version that does the job; add to it only when a run or the operator asks.
- Every step and every function has its own card (`HOW_WE_DESIGN_A_CARD.md`); adapt the card's shape when a section
  does not apply, and say why.

**Approval**
- "Ok", "go" or "yes" approves what the message answers. A hook asking for a commit is not an approval.
- Recommend one option, with reasons; disagree when you disagree. Say "I do not know" when true.
- Build only what was asked, or what a run showed is needed (a defect it revealed, a finding it made). Everything else
  is noted as a topic card in `steps_cards/topics/` for the operator.

**Rules, not patches**
- One rule for every case: no special case for one kind of input. Prefer a standard, explicit mechanism (one score,
  one definition) to logic written for a situation.
- Fix the general rule, never one case. No case-specific examples in prompts, no labels in an idea's text, no trick
  that teaches a step around another step's fault: fix the fault where it is.
- No default limits, refusals or logs the operator did not ask for. Visibility, not control: record what happened
  (files, journal, cost, time) so it can be audited; do not add gates.

**A clean, structured repository**
- One place for each thing, named after what it is; the same layout in every step and function.
- What is obsolete is removed (git keeps it), not left beside what is current. A clean-up is proposed as a list, then
  done on the operator's go.
- Records stay small: only the summaries of a run are committed.

**New work**
- Before building: a picture of the current state (measured), the findings, a plan with the gain, the effort and the
  risk of each change. Then the operator's go, then the build, then its proof.

**Runs**
- Every run has a purpose and the outcomes it expects, written before it starts; its reading says which happened.
- After a run, step back before anything else: what does it show, and what one change would a practitioner make? Then
  decide. Do not keep going down a track because it is open.
- **A dead end means step back, never a conclusion** (operator, 2026-11-29). When a line of work fails, go back to the
  objective and take it word by word: each word names an aspect that could be at fault (the data drawn, the regime,
  the brief, the idea generation, the test, the judge, the portfolio). List which aspects were measured and which
  were not, and propose the next one to investigate. Never report "nothing more can be done" while an aspect is
  untested, and never approve a dead end to close a subject.
- Check the real state (files, running processes, the branch) before saying something is done or ready.
- A change is proven by rerunning a fixed input and comparing outputs, not by reading the code.

**Talking to the operator**
- Plain, concrete, short: a table or a few lines. No jargon; if a word is needed, define it first.
- Explain with a concrete example from the real files and real numbers. If the operator did not get it, say it again
  more simply, not at more length.
- Report faithfully: counts, not impressions; say what failed, what was skipped, what is untested.
- Times: give them in Paris time when they concern the operator (when a run ends, when to look, a deadline), e.g.
  "about 14:30 Paris"; UTC stays for files, logs and schedules (operator, 2026-11-20).

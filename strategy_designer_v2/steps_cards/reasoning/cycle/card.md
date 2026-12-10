# Function card: cycle (the reasoning layer, topic 72; notion D, `../../common/reasoning_cycle.md`)

**Reframed 2026-12-10 (the operator's R1-R4; `validation/r4_frame.md`; `../../common/reasoning_cycle.md`).** The
cycle runs comparisons only (`SCRIPTS`: diagnosis, plan_test, comparison, read_test, challenge). The kinds' order is
comparison, then pipeline. A hypothesis `out of frame` is never chosen; a pipeline child is `waiting for its parent`
until its parent is `supported`. A pipeline plan is written as a **research direction**: `C_run/directions/H.json`
(theme, target_box, information, gap, gap_points, evidence, rank, command) and `H.theme.txt`; its status is `research
direction`. **The report ends with the ranked research directions** (the gap in points, largest first; unmeasured after,
oldest first), each with its `run_brief` command (`--theme "$(cat H.theme.txt)" --data-use 2 [--target-box "..."]`), and
lists the hypotheses out of the frame; its aspects table covers the frame's five aspects. The judge's, the replay's
and the pipeline-brief sections are gone. Where this card below says otherwise, this paragraph rules.

A function card, not a step card (`../../orchestration/README.md`): no model of its own, so no prompt, no model
variants. It has what a function needs: its turn, its rule of choice, its stops, its state, its visibility.

## Business objective, one question
**What should we test next to explain and fix where the portfolio is weak, and what did each test teach us?**
(The question of `common/reasoning_cycle.md`.) The cycle answers it by running a campaign: one diagnosis, then turns,
each on the open hypothesis the rule chooses, until a stop.

## Input and output
- **Input:** a campaign name `C`, the pinned venv, optionally a portfolio file (default: the live portfolio,
  `trading-bot/portfolios/v8_24coins/portfolio.json`), a budget in USD, a number of turns.
- **Output** (`reasoning/cycle/C_run/`): the register `hypotheses.json`, the journal `journal.jsonl`, the report
  `report.md`, the index `INDEX.md`. The steps' own files stay in their folders (`../README.md`).

## What a campaign is
**A campaign is one diagnosis of a portfolio version, then a sequence of turns; each turn takes the open hypothesis the
rule chooses, has its test planned with expected outcomes, runs it, has the verdict read and challenged, and adds what
it learned to the register.** The cycle chooses and calls; the steps judge. Its state is the steps' files: nothing is
kept anywhere else, so a campaign stopped for any reason resumes.

## A test of a hypothesis (the word the turn needs)
A hypothesis can be tested more than once (its challenge reopened it, or its verdict was `open`). **Test 1 of `H001`
has the id `H001`; test k has the id `H001.k`.** Every file of a test is named by the test id, in the step's folder
(`plan_test/C_run/H001.2.json`, `comparison/C_run/H001.2.json`, ...). The plan of test k (k ≥ 2) is the redo the
challenge of test k-1 named, copied by the cycle to `cycle/C_run/plans/H001.k.json`; with no redo named, `plan_test`
writes it. (`../README.md`, the contracts.)

## The start
The diagnosis, once per campaign: `diagnose.py --campaign C [--portfolio P]`, skipped when
`diagnosis/C_run/hypotheses/` exists.

## One turn
1. **Rebuild the register** `hypotheses.json` from the steps' files: every hypothesis of
   `diagnosis/C_run/hypotheses/` and `read_test/C_run/hypotheses/`, its tests, its status by the rule below.
2. **Choose** one open hypothesis by the rule of `reasoning_cycle.md`: the aspect with the fewest verdicts in the
   campaign (an untested aspect first), then a hypothesis never tested before a retest, then the cheapest test kind
   (`comparison`, `change`, `replay` (a hypothesis's test kind `rule`), then `pipeline`; for a reopened hypothesis,
   its redo's kind), then the oldest id.
3. **Plan:** its current test's plan: the redo (copied), else `plan_test.py --campaign C --hypothesis T`.
4. **Run:** kind `comparison` → `compare.py SPEC --out comparison/C_run/T.json`; `change` →
   `judge.py CHANGE --out judge/C_run/T.json`; `replay` → `replay.py SPEC --out replay/C_run/T.json` (SPEC and
   CHANGE: the plan's `spec`, `change` or `replay`, written to `cycle/C_run/inputs/T.json`). Checking a rule is a
   test like any other; adopting it is the operator's (2026-12-10). A replay whose part is not built yet (the frame
   stops with "not built yet"): journalled "not run", not a failure; the hypothesis waits ("awaiting the part") and
   is listed in the report; the turn ends; once the part is built, the hypothesis is open again on the same test and
   its next turn runs it. Kind `pipeline`: not run before the operator's switch 3; the hypothesis waits
   ("awaiting the pipeline") and its brief goes to the report; the turn ends. Kind `rule` (a rule planned in words
   before 2026-12-10): never run; the test is finished without a verdict and the hypothesis's next test is planned
   again (a replay). Kind `untestable`: not run; the
   hypothesis is untestable, its information request goes to the report; the turn ends.
5. **Read:** `read_test.py --campaign C --hypothesis T`.
6. **Challenge:** `challenge.py --campaign C --hypothesis T`.

## The status of a hypothesis (rebuilt every turn, never edited by hand)
From its latest test:
| Latest test | Status |
|---|---|
| none | `open` (or the status its file states, e.g. `untestable`) |
| a plan of kind `untestable` | `untestable` |
| a plan of kind `pipeline` | `awaiting the pipeline` |
| a plan of kind `replay`, no result, its part not built (`replay/helper/parts/<part>.py` absent) | `awaiting the part` |
| a plan of kind `rule` (before 2026-12-10) | `open`: its next test is planned again |
| a challenge `reopen` | `open`, with its redo |
| a challenge `keep` | the verdict (`supported`, `rejected`, `open`) |
| a plan or a verdict, no challenge yet (a turn stopped midway) | `open`: the next turn finishes that test |
A test whose challenge is written is finished; an open hypothesis whose latest test is finished gets a new test.
**A turn stopped midway** (the budget, the operator, a failure) **is finished first when the campaign resumes**, before
the rule chooses again (as the loop finishes a stopped idea first): its hypothesis's latest verdict would otherwise
move the choice to another aspect and leave the test without its challenge.

## Stopping
- **`--budget USD`:** the campaign's spend (the sum of the journal's USD) is checked before each step call; at or over
  the budget, the cycle stops and says so. The step that crosses it finishes (as the loop does).
- **`--turns N`:** the campaign's finished turns (the lines of `INDEX.md`) reach N.
- **No open hypothesis** remains.
- The operator stops it at any time. Nothing is lost: a step whose output exists is not called again.
No default limit.

## Failures
A step whose helper fails (exit code not 0) or writes nothing: the cycle writes the journal line with the exit code
and stops, saying which step and test. A refused model call (`common/lib.py`, `SERVICE_REFUSED`) stops it the same way;
the step is called again when the campaign is resumed. No retry.

## Visibility
- **The journal** (`journal.jsonl`): one line per step call: `at`, `campaign`, `turn` (0 for the diagnosis), `step`, `hypothesis` (the test id),
  `action` (`called`, `called: its helper failed (exit N)`, `called: it wrote nothing`, `skipped: its output exists`,
  `copied: the challenge's redo`, `not run: ...`),
  `usd` (the step file's `cost`), `seconds`, `outputs`, `log` (the helper's output, `logs/<test>/<step>.txt`).
  One line for each stop (`step: "stop"`, its reason).
- **The index** (`INDEX.md`): one line per finished turn: the turn, the test, the aspect, the kind, what happened
  (the verdict and the challenge's decision, or "awaiting the pipeline", "untestable"), the turn's USD.
- **The report** (`report.md`, rewritten at each stop): every hypothesis with its aspect, status, verdicts and one
  line; the aspects tested and not tested (with why: no hypothesis, untestable, awaiting the pipeline, open); the
  information requests; the changes the judge found helpful; the pipeline briefs waiting; the rules replayed, with
  their verdict (a rule that helps is the operator's to adopt); the replays waiting for their part; the cost by step.
  **An untested aspect is never reported as a dead end** (CLAUDE.md): it is listed as "not tested", with the next
  thing to do.

## Storage
```
reasoning/cycle/
  card.md                         this card
  helper/cycle.py                 the function
  helper/test_cycle.py            its tests
  helper/stubs/                   tiny step scripts writing fixture files in the contracts' shapes (the proof)
  validation/reading.md           the proof's reading
  proof_run/                      the proof's campaign (stubs): its steps' folders and its cycle/proof_run/
  <C>_run/                        a campaign: hypotheses.json, journal.jsonl, report.md, INDEX.md,
                                  plans/ (copied redos), inputs/ (specs and changes given to the code steps), logs/
```

## How to call it
```
python3 reasoning/cycle/helper/cycle.py --campaign C --python VENV [--portfolio P] [--budget USD] [--turns N]
```
- The environment (`common/pinned_environment.md`): started with another Python and `--python VENV`, it starts again
  on the venv; every step is started with the venv.
- **For the proof only:** `--steps FILE` (a JSON map `{step: script}` replacing the steps' scripts: `diagnosis`,
  `plan_test`, `comparison`, `judge`, `read_test`, `challenge`; the scripts get the contracts' arguments) and
  `--root DIR` (the folder holding the steps' folders, default `reasoning/`; given to the step scripts as the
  environment variable `REASONING_ROOT`). The real steps ignore both.

## Checks in code
Refused before any call: a campaign name with a `/` or ending in `_run` (the folder adds it); a budget or a number of
turns that is not positive.

## Done when (expected results, written before the proof ran)
The proof uses stubs (`helper/stubs/`): no model call, no backtest. Each item names the test that checks it.
1. **The choose rule** on a hand-made register (`test_choose_*`):
   - an aspect with no verdict comes before an aspect with one, even when its test is dearer;
   - between equal aspects, `comparison` before `change` before `pipeline`;
   - between equal aspects and kinds, the lower id;
   - a hypothesis whose challenge said `reopen` is open again and its next test's plan is the redo (kind, spec,
     expected outcomes), copied, not planned again.
2. **A campaign of 4 turns** (`test_campaign_four_turns`): the diagnosis once, then per turn the steps in the order
   plan_test, run (compare or judge by the plan's kind), read_test, challenge; the stubs' call log shows exactly that
   order; the register, the journal (one line per call), the report and the index (4 lines) are written.
3. **The budget** (`test_budget_and_resume`): with each step costing 0.10 USD (the diagnosis 0.10) and a budget of
   0.35 USD, the cycle stops after the 4th call (diagnosis, plan_test, compare, read_test: 0.40 USD; the call that
   crossed it finished); the journal ends with the stop and its reason. Rerun with a budget of 10 USD: no finished
   step is called again (the stubs' call log has each (step, test) once), and the campaign goes on to its end.
4. **Not run** (`test_pipeline_and_untestable`): a `pipeline` plan and an `untestable` plan call no compare, judge,
   read_test or challenge; the first hypothesis is "awaiting the pipeline" with its brief in the report, the second
   `untestable` with its information request in the report.
4b. **Replays** (2026-12-10, the real frame `replay.py` run from the test's folder with a stub part, never in `parts/`):
   a `replay` plan is run, read and challenged, its spec given as written, its result in `replay/C_run/`
   (`test_a_replay_plan_is_run_read_and_challenged`); a part not built yet is "awaiting the part", listed, not a
   failure, and runs once built (`test_a_replay_whose_part_is_not_built_waits_then_runs`); a `rule` plan of before
   2026-12-10 is planned again (`test_a_rule_planned_in_words_is_planned_again_as_a_replay`); replay before pipeline
   (`test_choose_replay_after_change_before_pipeline`).
5. **The aspects not tested** (`test_report_aspects`): the report lists the aspects with a verdict as tested and every
   other aspect of the fixed list of ten as not tested, with why, and the words "dead end" appear nowhere in it.
And the proof's campaign (`proof_run/`, read in `validation/reading.md`) runs the stubs end to end on the 2026-12-09
style hypotheses and is read against items 2 to 5.

Status: **met** with the stubs, 2026-12-10 (`validation/reading.md`): the 11 tests passed; with replays (2026-12-10), 14 tests pass (4 for replays); the proof's campaign gave the
8 turns, 26 calls and 2.60 USD predicted before it ran. Untested: the real steps (not built yet when this was built).

## Open (for the designer and the operator)
Adopted in `../README.md` by the designer (2026-12-10, `892d324fe0e`), and followed here: the test id `H001.2` (every
step accepts `--hypothesis H001.2`; a retest's plan is the challenge's redo, copied to `cycle/C_run/plans/`); the
`untestable` plan with its information request under `request`; the judge's result `"verdict": "helps" | "does not
help"` with `"decided_by"`. Still open:
- **Hypotheses from the operator** (`source: operator`): no folder in the contracts; proposed
  `reasoning/cycle/C_run/operator/H0xx.json`, read into the register like the others (not built).

## What this function does not do
It does not judge a verdict, write a hypothesis, run a pipeline brief, or change anything that trades.

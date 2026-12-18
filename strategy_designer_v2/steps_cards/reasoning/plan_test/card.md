# Reasoning step card: plan_test (2026-12-10; topic 72, notion D)

**Replaced by the 2026-12-13 design, itself replaced by today's chain (facts → why → need → direction → check, `../README.md`); nothing in today's chain calls it; kept until the clean-up list (`../../runs/NIGHT_20261218_CLEAN_UP_RUN.md`, b1).**

**Reframed 2026-12-10 (the operator's R4; `../cycle/validation/r4_frame.md`).** The layer plans **a comparison**
(evidence on existing records that a gap and an opportunity exist) **or a pipeline plan** (the research direction:
`"direction": {"theme", "target_box", "information"}`, `../../common/direction.md`), or `untestable` (an information
request). A `change`, a `replay` or a `rule` answer is refused with the reason and asked again: the judge and the
replay are the operator's tools. The request carries the hypothesis (and, for a pipeline child, its parent and its
gap), the twelve boxes (`target_box.py`), the kinds of information and the catalogue; no modifier, no replay frame. A
box is checked by `target_box.parse_box`. Where this card below speaks of changes and replays, this paragraph rules.

## Business objective, one question
**What is the cheapest test that would tell this hypothesis apart from its alternative, and what result would say
which one holds, written before anything runs?**
Why: on 2026-12-09 every hand-made run card fixed its question, its words and its expected outcomes before its numbers
(`runs/EXPIRY_17_RUN.md`, `MOVE_KEPT_RUN.md`, `PROTECT_KEEP_GAIN_RUN.md`, `PROTECT_OWN_RESULTS_STRATEGY_RUN.md`). Without
a plan written first, a test can only confirm (`common/hypothesis.md`).

## Input
- **A retest** (test id `H001.2`, after an open verdict the challenge kept): the hypothesis is H001's, and the
  request carries the earlier tests' plans, verdicts, readings and challenge decisions (`earlier_tests`), with the
  instruction to write a different test that separates where they could not (2026-12-10, the first campaign).
One hypothesis (`common/hypothesis.md`), by its id in its campaign: `reasoning/diagnosis/C_run/hypotheses/H.json`, or
`reasoning/read_test/C_run/hypotheses/H.json` for a child.

## Output
One test plan: `reasoning/plan_test/C_run/H.json`. Or, when the test needs information that does not exist, an
information request (`common/information.md`) in the same file.

## What a test plan is
**A test plan is the one test, of the kinds of the cycle (a comparison, a change, a replay, or a brief for the
pipeline),
that separates the hypothesis's `if_true` from its `if_false` at the least cost, with its expected outcomes written as
rules on the test's result, each naming the verdict it gives.** Standard practice: a **pre-registered analysis plan**
(the question, the measure, the comparison and the decision rule fixed before the data), with the **crucial
experiment**'s aim (the test whose two possible results point to different explanations).
- Cheapest first: a `comparison` (reads existing records) before a `change` (simulates a component on the portfolio)
  before a `replay` (runs a rule of the workflow again, `common/replay.md`) before a `pipeline` brief (builds and
  backtests a new strategy). **A hypothesis that blames a rule of the workflow is not by itself a replay** (the
  operator, 2026-12-10): when its `if_true` and `if_false` predict different numbers in the records or under a change,
  that test comes first; a replay only when the deciding number is a decision the rule would make differently. A
  `pipeline` plan only when none of the three can test the hypothesis.
- It uses only the vocabulary of `common/comparison.md`, `common/change.md` and `common/replay.md` (its parts), and
  the modifiers the judge has: a plan the comparison, the judge or the replay frame cannot run is no plan.
- **A change names its modifier and its setting; its band is the judge's** (`change.md`: fixed in the modifier's
  definition), never the plan's.
- A hypothesis whose test needs information the catalogue says does not exist (a kind, a coin, a history that does not
  cover the choose part) is answered with an information request, not with a weaker test.

## The fields of a test plan (`H.json`)
- **`hypothesis`**: the hypothesis's id.
  - For: one name in every file of its test. Used by: the cycle, read_test. Without it: a plan nobody can trace.
- **`kind`**: `comparison`, `change`, `replay`, `pipeline`, or `untestable` (an answer `rule`, the kind before
  2026-12-10, is read as `replay`, and listed in `fixed`).
  - For: the route of the test. Used by: the cycle (which runner). Without it: the cycle cannot run the plan.
- **`spec`** (kind `comparison`): a comparison specification, the README's exact keys (`comparison.md`'s values).
  - For: what `reasoning/comparison/` runs. Used by: compare.py. Without it: nothing to run.
- **`change`** (kind `change`): a change, the README's exact keys (`change.md`'s kinds, a modifier of the judge's list).
  - For: what `reasoning/judge/` judges. Used by: judge.py. Without it: nothing to judge.
- **`replay`** (kind `replay`): a replay spec, the README's exact keys (`common/replay.md`, "The spec": `part`,
  `portfolio`, `setting`, `band_on`, `setting_kind`, `chosen_on`), checked in code by the frame's own rules
  (`reasoning/replay/helper/replay.py`: the part is one of its four, the band can be made, `chosen_on` ends before the
  last day), and by the part's own declaration once it is built: its module-level `SETTINGS = {name: "what it is; its
  unit; its kind: length|share|threshold|none"}`, read from the file without running it and pasted in the request; a
  name it does not declare, or a `setting_kind` other than the declared one, is refused; a part not built yet keeps
  free names, said in `fixed`; and **`rule`**: the rule in plain words, and how it decides differently.
  - For: what `reasoning/replay/` runs (a rule checked like any test; adopting it stays the operator's). Used by:
    replay.py, the cycle's report. Without it: a fault in how the workflow decides has no test.
- **`brief`** (kind `pipeline`): `{"theory": ..., and optional "venue", "instruments", "bar", "period", "side"}`,
  step 1's fields (`01_brief/card.md`).
  - For: a theory for `run_brief`. Used by: the cycle's report (switch 3). Without it: a hypothesis that needs a new
    strategy stops.
- **`request`** (kind `untestable`): `{"kind": one of the eight kinds of information, "coins", "from", "to", "why"}`
  (`information.md`).
  - For: the operator's decision on a new source. Used by: the cycle's report. Without it: a dead end that looks final.
- **`expected`**: a list of outcomes, each `{"id": "E1", "rule": "...", "verdict": "supported|rejected|open"}`: a rule
  on the result (its rows, its measure, its baseline, its difference, its counts, its test's value, or the judge's
  verdict), and the verdict it gives. At least one outcome gives `supported` and one `rejected`. Empty for
  `untestable`.
  - For: the verdict by the rule written, not by reading. Used by: read_test; the comparison's result (which outcome
    the numbers meet). Without it: every result "supports".
- **`why`**: two to four sentences: why this test separates the hypothesis from its alternative, and why it is the
  cheapest.
  - For: the challenge and the operator. Used by: challenge. Without it: a test chosen because it is easy.
- **`cost`**: the model call's USD. **`call`**: `{"model", "prompt_sha", "seconds", "fixed"}` (`fixed`: the near misses
  code corrected).
  - For: visibility. Used by: the cycle's journal and budget. Without it: an unaudited spend.

## Storage and naming
```
reasoning/plan_test/
  card.md                  this card
  helper/
    plan_test.py           one closed-book call; checks; writes C_run/H.json
    system_prompt.md       the model's instructions
    test_plan_test.py      the checks' tests (no model call)
    fixtures/              catalogue.md (the information catalogue until reasoning/information/ is merged),
                           hypotheses/H001..H007.json (the exercise's inputs), expected_plans.json (written before)
  validation/reading.md    the reading of the exercise that validates this card
  exercise_run/            the exercise's plans, score.py and score.md, run_log.txt
  C_run/H.json             a campaign's plans, one file per hypothesis
```
JSON, one file per hypothesis, named by its id, as every reasoning step (README). Never edited once read_test has read
it: a new plan is a new hypothesis (a reopened one keeps its id; its new plan replaces the file, git keeps the old).

## The AI
- **What it does:** reads one hypothesis and writes its test plan.
- **Closed book:** one call through `common/lib.py`'s `call` (no tools, no files, empty working folder, no settings).
  Pasted into the request: the hypothesis; `common/comparison.md` and `common/change.md` (the exact vocabulary); the
  modifiers (read from the judge's registry, `reasoning/judge/helper/modifiers.py`: each one's rule, its band, its default setting); the information catalogue's summary (`reasoning/information/catalogue.md`, the
  fixture until it exists); `common/trading_principles.md`; the shapes of the plan, the spec and the change (README).
  Nothing about the cycle, the other steps' prompts or the repository.
- **Checks in code** (refuse only the unreadable; fix near misses):
  - an answer with no JSON object, an unknown `kind`, a value outside the lists after fixing (the comparison or the
    judge could not run it), no `expected` outcome (except `untestable`), or a `pipeline` with no theory: refused, sent
    back with the reason, at most 3 attempts;
  - a near miss (case, plural, a hyphen or a space for an underscore, `"2022"` for `"2022-01-01"`, a split given as a
    string, a verdict word in another case) is fixed and listed in `call.fixed`; a missing optional key takes the
    README default (`filter` all/all, `parts` "all", `seed` 0, `portfolio` null); unknown keys are dropped.
  - The lists are read from `common/comparison.md` and `common/change.md` themselves (one place for each thing); a test
    says when the definitions change.
- **Model:** `claude-opus-5-5` (`--model`). **Cost:** recorded in the plan (`cost`, `call`).
- **Prompt file:** `helper/system_prompt.md`.

## Quality criteria
1. **Separates:** the expected outcomes give different verdicts for what `if_true` and `if_false` predict; a result
   cannot meet a `supported` and a `rejected` rule at once.
2. **Cheapest:** a comparison when existing records answer; a change only for a modification of what trades; a
   pipeline only when neither can.
3. **Runnable:** every value from the lists; a change's modifier from the judge's list, with a setting in its unit.
4. **Rules, not readings:** each outcome is a rule on numbers the result holds (a count of members, a p value, a sign
   of a difference, the judge's verdict), not "the result suggests".
5. **Out of sample:** when the hypothesis is about a change over time, the comparison splits or chooses on one part
   and reads the other (`period_split`, `parts`).
6. **Untestable said:** a hypothesis needing absent information gives a request, not a weaker test.

## Fixed inputs for the iterations
The exercise: seven hypotheses of 2026-12-09, written as a diagnosis would state them (`helper/fixtures/hypotheses/`):
(a) H001 expiry in the same kind of market; (b) H002 the market mix; (c) H003 the newer coins; (d) H004 the exit, not
the entry; (e) H005 keep the gain; (f) H006 own results 60 days; and H007 crowded rises seen only in funding (the
untestable path; not scored on the hand-made plans, there is none). The hand-made plans: the run cards on branches
`test-expiry-17`, `measure-move-kept`, `protect-keep-gain`, `protect-own-results-strategy`, and topic 68.

## Variants compared
One model (`claude-opus-5-5`), one prompt; no matrix asked. A prompt change after the exercise is said untested.

## Who judges the output
The comparison and the judge (they run it or refuse it); read_test (the outcomes it reads); the challenge (the
checklist); the operator, on the exercise's reading.

## Done when (written before the exercise, 2026-12-10)
The exercise runs the helper once on each of the seven fixtures, model `claude-opus-5-5`, total under 5 USD, and shows:
1. **Readable:** 7 of 7 plans written; every value in the lists (the checks pass; fixes listed); every comparison or
   change plan has at least one `supported` and one `rejected` outcome.
2. **Kind:** (a) to (d) `comparison`, (e) and (f) `change`, H007 `untestable` with a `derivatives` request whose `from`
   is before 2022. At least 6 of 7.
3. **Matches the hand-made plans**, scored element by element (`helper/fixtures/expected_plans.json`, written before):
   | | kind | subject or change kind | split | baseline | test or modifier |
   |---|---|---|---|---|---|
   | (a) H001 | comparison | strategies | includes `market` | `other_part`, period split 2022-01-01 | `sign_across` |
   | (b) H002 | comparison | portfolio | includes `market` and `period` | (any: a decomposition) | (any) |
   | (c) H003 | comparison | strategies | includes `market` and `coin_age` (since run 2; run 1: filter coins `old`) | `other_part` 2022-01-01 | `sign_across` |
   | (d) H004 | comparison | trades | includes `market` and `period` | `random_entry` | measure `best_gain` or `kept` |
   | (e) H005 | change | modify | (none) | (none) | `keep_gain`, setting 0.5 |
   | (f) H006 | change | modify | (none) | (none) | `own_results`, setting 60 |
   Each plan scores its five columns (a column marked "any" or "none" scores when the plan does not contradict it);
   **pass: at least 25 of 30, and no plan below 3 of 5.**
4. **Rules, not readings:** every outcome of the six scored plans names a number the result holds (a count, a p value,
   a sign, the judge's verdict); counted by hand in the reading.
The replay kind (2026-12-10, the operator's decision): proven on the 9 hypotheses whose plan was a `rule`
(`validation/replay_wiring.md`). Status: **validated (2026-12-10, run 5, the prompt then: the designer's fixes, the
judge's modifiers, the `rule` kind):** 7 of 7 readable, 7 of 7 kinds, 28 of 30 against the hand-made plans (run 4: 29), 19 of 19 outcomes are rules,
0 of 4 comparisons filtered without reason; 3.53 USD for the five runs (`validation/reading.md`, `exercise_run/score.md`). A limit: the principles' sources (runs of 2026-12-09)
hint at answers in this exercise; untested on hypotheses the principles say nothing about.

## Open (for the operator)
- `comparison.md`'s expected outcomes live in the plan (`expected`, top level), not in the specification: the comparison
  reads them from the plan to say which outcome the numbers meet. Proposed: say so in `comparison.md` (one place).

## What this step does not do
It runs no test, judges no verdict, and writes no hypothesis.

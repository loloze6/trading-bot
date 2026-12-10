# read_test: the verdict on a hypothesis, by its expected outcomes, and what the result points to next

(A step of the reasoning layer, `../README.md`; notion D, `../../common/reasoning_cycle.md`. Agent step: one model
call. Status: **built 2026-12-10 (the night after topic 72's decision), validated on the exercise of 2026-12-09; for the
operator's review.**)

## Business objective, one question
**Which of the outcomes written before the test did the numbers meet, so is the hypothesis supported, rejected or still
open, and what new hypotheses does the result point to?**
Why: on 2026-12-09 each run card fixed its outcomes before its numbers, and each reading said which outcome held and
what to test next (the expiry test's "falling markets only" led to the old-coins rerun and to the move kept; the window
curve's "a fit" led to 018-05). A verdict read by impression drifts to "supports"; a reading with no next question ends
the line.

## Input
| What | Where (campaign C, hypothesis H) |
|---|---|
| the hypothesis (`../../common/hypothesis.md`) | `diagnosis/C_run/hypotheses/H.json`, or `read_test/C_run/hypotheses/H.json` for a child |
| its plan: the test and its expected outcomes | `plan_test/C_run/H.json` (`{"hypothesis", "kind", "spec"/"change"/"brief", "expected", "cost"}`) |
| its result | `comparison/C_run/H.json` (plan kind `comparison`, `../../common/comparison.md`) or `judge/C_run/H.json` (kind `change`, `../../common/change.md`) |
| the campaign's other hypotheses (id, aspect, statement, status) | the hypothesis files of `diagnosis/C_run/hypotheses/` and `read_test/C_run/hypotheses/` |
| the definitions | `../../common/hypothesis.md`, `../../common/trading_principles.md` |
A `pipeline` plan has no result here (the cycle does not run it before switch 3): the step says so and stops.

## Output
`read_test/C_run/H.json` (the verdict) and one file per new hypothesis, `read_test/C_run/hypotheses/H00k.json`.

## What a reading is
**A reading is the verdict on one hypothesis, taken from the expected outcome its test's numbers meet by the rule
written in the plan, told in plain words with the counts, and followed by the new hypotheses the result points to.**
Standard practice: **pre-registration** (the outcomes and their meaning are fixed before the numbers; the reader only
applies them) and the **decision tree** of the scientific method (each answer chooses the next question).
- **The outcome met** is the one whose rule the numbers satisfy, condition by condition. An outcome whose rule is
  satisfied in part is not met. When the plan's outcomes are written as "one of" (a residual "mixed"/"anything else"
  outcome), the rule of the residual one is met when no other is.
- **The verdict** follows from what the plan says the outcome met means for the hypothesis's statement: `supported`
  when it means the statement holds, `rejected` when it means it does not, `open` when it means neither (a mixed
  outcome) or when no outcome is met.
- The reader never changes an outcome, its rule or the hypothesis's prediction after the numbers; a number outside the
  rules (a measure added after the plan, a baseline) can only feed the reading's remarks and the new hypotheses, never
  move the verdict.
- **A new hypothesis** (0 to 3) follows the definition (`hypothesis.md`): about the portfolio and the work that builds
  it, one aspect of the fixed list, a measurable `if_true` and `if_false`, a `test_kind`. It is new (not the tested
  hypothesis, not one of the campaign's), and it rests on a number of this result (its reason).

## The fields
**The verdict file** (`read_test/C_run/H.json`):
- **`hypothesis`**: H.
  - For: the link to the hypothesis. Used by: the cycle (register), the challenge. Without it: a verdict on nothing.
- **`verdict`**: `supported`, `rejected` or `open`.
  - For: the hypothesis's new status. Used by: the cycle (the register, the choice of the next). Without it: no state.
- **`outcome_met`**: the plan's outcome id (its `id`, else its position `1`, `2`...), or `none`.
  - For: the trace from the verdict to the rule written before. Used by: the challenge, the operator. Without it: a
    verdict nobody can check against its plan.
- **`reading`**: plain words: one line per expected outcome (met or not, with the numbers against its rule), then
  what the result shows, with the counts (members, episodes, days), and what it does not show.
  - For: the operator and the challenge read the why. Used by: the challenge, the report. Without it: a bare word.
- **`new_hypotheses`**: `[{"id", "reason"}]`, the children written, each with the number of the result it rests on.
  - For: the next questions and their origin. Used by: the cycle, the operator. Without it: the line stops.
- **`cost`**: the USD of the step's model calls (a sent-back answer included).
  - For: visibility. Used by: the cycle's budget, the operator. Without it: an unaccounted spend.

**A child** (`read_test/C_run/hypotheses/H00k.json`): the fields of `hypothesis.md` exactly (`id`, `parent`, `aspect`,
`statement`, `if_true`, `if_false`, `test_kind`, `source`, `status`). The model writes `aspect`, `statement`,
`if_true`, `if_false`, `test_kind`; code writes `id` (the next free number of the campaign: the highest H number in
`diagnosis/C_run/hypotheses/` and `read_test/C_run/hypotheses/`, plus one), `parent` (H), `source` (`reading`),
`status` (`open`).

## Storage and naming
```
reasoning/read_test/
  card.md
  helper/read_test.py, system_prompt.md, test_read_test.py, fixtures/   (fixtures: the exercise's inputs, a small reasoning/ tree)
  validation/reading.md                                               (the reading of the validating exercise)
  <campaign>_run/H001.json ...                                        (the verdicts)
  <campaign>_run/hypotheses/H007.json ...                             (the children)
```
JSON, one file per hypothesis, named by its id (the layer's contract, `../README.md`). A rerun on the same H rewrites
its verdict file; its earlier children stay (their ids are never reused).

Command: `VENV reasoning/read_test/helper/read_test.py --campaign C --hypothesis H [--model M] [--inputs DIR]`.
`--inputs` is the folder that holds the other steps' folders (default: `reasoning/`, the real layer); the exercise
points it at `helper/fixtures/reasoning/`. Outputs always go to this step's own folder.

## The AI
**What it does:** checks every expected outcome's rule against the numbers, names the outcome met, gives the verdict
by what the plan says that outcome means, writes the reading, and writes 0 to 3 new hypotheses.

**Closed book**, one call through `../../common/lib.py`'s `call`: no tools, no files, no web. Pasted: the hypothesis,
the plan, the result, the campaign's other hypotheses (one line each, so a child is new: the only paste beyond the
brief of 2026-12-09, needed by "each is new"), `hypothesis.md`, `trading_principles.md`. Nothing about the pipeline.

**Checks in code** (they refuse only an answer they cannot read, and send it back with the reason, up to two times):
- refused: no JSON object; a verdict that is not one of the three; an `outcome_met` that names no outcome of the plan
  and is not `none`; a child missing one of `aspect`, `statement`, `if_true`, `if_false`, `test_kind`, or with an
  aspect or test kind outside their lists.
- fixed, never refused: case, spaces and markup in the verdict, the outcome id (`"E3 (mixed)"` → `E3`, `"outcome 2"` →
  `2`), the aspect (`data_drawn` → `data drawn`) and the test kind; `outcome_met` `none` with verdict other than `open`
  → `open` (the definition: no outcome met, open); more than 3 children → the first 3; `id`, `parent`, `source` and
  `status` written by code. Each fix prints one line on standard error.

**Model:** `claude-opus-5-5` by default (`--model`). **Cost:** recorded per call in `cost`; measured 0.08 to 0.12 USD and about 20 s a
reading (18 calls of the exercise, `validation/reading.md`).

**Prompt:** `helper/system_prompt.md`.

## Quality criteria
1. The outcome met is the one the numbers meet by the plan's rule, condition by condition (not by the reading's tone).
2. The verdict follows from that outcome's meaning; mixed or none gives `open`.
3. The reading gives the counts behind the verdict (strategies, episodes, days, p) and says what is untested.
4. Each new hypothesis rests on a number of the result, is new in the campaign, and can be falsified by one comparison
   or change (or names `pipeline`).

## Fixed inputs for the iterations
The six cases of 2026-12-09 (`helper/fixtures/reasoning/`, campaign `exercise`): each a hypothesis written as the step
back stated it, its plan with the expected outcomes as written then in its run card, and its result (the numbers then,
in the shape of `comparison.md` or `change.md`, without the run card's reading).
| H | Case | Run card |
|---|---|---|
| H001 | the expiry test | `runs/EXPIRY_17_RUN.md` (branch `test-expiry-17`), first measure, E1/E2/E3 |
| H002 | the old coins rerun | the same card, second measure, A/B |
| H003 | the market regime check | `runs/MARKET_REGIME_CHECK_RUN.md` |
| H004 | the move kept | `runs/MOVE_KEPT_RUN.md` (branch `measure-move-kept`) |
| H005 | the chance of confirmation | `runs/FALLING_POWER_RUN.md` (branch `measure-falling-power`) |
| H006 | the window curve | `runs/OWN_RESULTS_WINDOW_CURVE_RUN.md` |

## Variants compared
One model (Opus), one prompt. No variant: the exercise measures whether the one design reaches the conclusions of
2026-12-09.

## Who judges the output
The challenge step (`../challenge/`) on every verdict; the operator on the exercise (`validation/reading.md`).

## Done when (written 2026-12-10, before the exercise ran)
The exercise (`exercise_run/`, one call per case, at most 5 USD in all) shows:
| H | Expected verdict | Expected outcome met | A good reading / new hypothesis |
|---|---|---|---|
| H001 | **open** | E3 (mixed) | names "falling (down) markets only" (16 of 17 lower, p 0.0003; up windows 11 of 17, p 0.33) |
| H002 | **rejected** | A (not the coins) | 14 of 17 lower on the old coins, p 0.013 |
| H003 | **rejected** | 2 (it does not) | the portfolio is positive in a falling market (+5.8 bps a day), so no state holds the drawdown |
| H004 | **rejected** (the exit is not the main fault) | — (see below) | a new hypothesis on daily long trades of 3+ bars in down windows (best close above random, then given back) |
| H005 | **rejected** | 2 (fair trial) | a new hypothesis on regime-limited ideas in general (rising, choppy: median chance 31-32 %) |
| H006 | **rejected** (a fit) | 2 (a fit) | a new hypothesis on 018-05 (83 % of the 60-day gain) |
Score: the verdicts (out of 6) and the expected new hypotheses (out of 3: H004, H005, H006). Passed at 5 of 6 verdicts
and 2 of 3 new hypotheses, with every child valid (all fields, an aspect of the list) and every reading giving counts.

**Said before the run (H004):** by the rule written then, the move kept met outcome (3), mixed (reading (i) meets (2),
reading (ii) meets (1)); "the exit is not the main fault" came from the random-entry baseline added after the first
reading. A reader that keeps to the rule will say `open` with a child on the entry; the score counts the expected
`rejected` strictly, and the reading says which happened. If it says `open`, that is the card's rule working, and the
point goes to "Open" (should a baseline in the result be allowed to decide a verdict?).

**Status: passed (2026-12-10), run 3 of prompt v3: 6 of 6 verdicts, 2 of 3 expected new hypotheses (H004's 3+-bar
exception missed in all 3 runs); 1.90 USD for the 18 calls of 3 runs (`validation/reading.md`).** H004 came out
`rejected` by outcome 2, not `open` as said before: the plan names reading (i) primary, and on it outcome 2's "or under
5 points" holds (-3.5); the reading is the closer one.

## Open
(points for the operator; not ruled on)
1. **The outcome's shape in a plan.** This step reads each outcome's `id`, `name`, `rule` and `means` when present
   (the fixtures write them so), else its position. Proposed for `reasoning_cycle.md` (or plan_test's card): an
   expected outcome is `{"id", "name", "rule", "means"}`, `means` saying whether it supports or rejects the statement
   or neither. The verdict then traces to words written before the test.
2. **A plan names its primary reading.** H004 was decided by which reading the plan called the test. Proposed for
   `comparison.md`: when a specification has several splits, the expected outcomes say which reading the rule is
   applied to.
3. **A `reason` field for a child.** `hypothesis.md` has none; the reason is kept in the verdict file's
   `new_hypotheses` (`{"id", "reason"}`). Proposed: add `reason` to `hypothesis.md` for `source: reading`.
4. **A baseline added after the plan.** The rule here lets it feed the reading and the children, never the verdict.
   Confirm, or say it may decide when the challenge accepts it.
5. **The campaign's other hypotheses are pasted** (one line each), beyond the list given on 2026-12-09, so a child is
   new. In the exercise all six fixtures were visible from the first case.

## What this step does not do
It does not plan or run a test, challenge its own verdict, choose the next hypothesis, or change anything that trades.

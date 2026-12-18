# read_test: the verdict on a hypothesis, by its expected outcomes, and what the result points to next

**Replaced by the 2026-12-13 design, itself replaced by today's chain (facts → why → need → direction → check, `../README.md`); nothing in today's chain calls it; kept until the clean-up list (`../../runs/NIGHT_20261218_CLEAN_UP_RUN.md`, b1).**

**Reframed 2026-12-10 (the operator's R4; `../cycle/validation/r4_frame.md`).** A result is a comparison's. **A
supported verdict ends in its research direction:** one new hypothesis of test kind `pipeline`, with `gap_points` (the
gap's size in points of return, read from the result, never estimated; null when the result measures no return) and
`gap_evidence` (the table and cells); an answer without it is sent back. **A rejected verdict steps back:** new
hypotheses, if any, on another aspect or market state. New hypotheses are in the frame (`../../common/hypothesis.md`);
one outside it is written with status `out of frame`. The request no longer lists the changes a fix can be (the
judge's modifiers): a fix of the portfolio is the operator's. Where this card below says otherwise, this paragraph rules.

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
| its plan: the test and its expected outcomes `[{"id", "rule", "verdict"}]` | `plan_test/C_run/H.json`; for a retest (`H001.2`, `../README.md`, "a test id"), `cycle/C_run/plans/H001.2.json` |
| its result | `comparison/C_run/H.json` (plan kind `comparison`, `../../common/comparison.md`), `judge/C_run/H.json` (kind `change`, `../../common/change.md`) or `replay/C_run/H.json` (kind `replay`, `../../common/replay.md`: its decisions today and replayed, its check that today is reproduced, the judge's rows, its verdict) |
| the campaign's other hypotheses (id, aspect, statement, status) | the hypothesis files of `diagnosis/C_run/hypotheses/` and `read_test/C_run/hypotheses/` |
| the definitions | `../../common/hypothesis.md`, `../../common/trading_principles.md` |
H is a test id: the hypothesis's own id (`H001`) or a retest (`H001.2`, the hypothesis `H001`). A `pipeline` plan (not
run before switch 3) and an `untestable` one (an information request) have no result here: the step says so and stops.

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
  hypothesis, not one of the campaign's), and it rests on numbers of this result (`rests_on`: the result file and the cells it cites).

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
- **`new_hypotheses`**: the ids of the children written (each child's `rests_on` says what of the result it rests on).
  - For: the next questions and their origin. Used by: the cycle, the operator. Without it: the line stops.
- **`cost`**: the USD of the step's model calls (a sent-back answer included).
  - For: visibility. Used by: the cycle's budget, the operator. Without it: an unaccounted spend.

**A child** (`read_test/C_run/hypotheses/H00k.json`): the fields of `hypothesis.md` exactly (`id`, `parent`, `aspect`,
`statement`, `if_true`, `if_false`, `test_kind`, `rests_on`, `source`, `status`). The model writes `aspect`, `statement`,
`if_true`, `if_false`, `test_kind` and the cells `rests_on` cites; code writes the result file before them, and `id` (the next free number of the campaign: the highest H number in
`diagnosis/C_run/hypotheses/` and `read_test/C_run/hypotheses/`, plus one), `parent` (the hypothesis of H), `source` (`reading`),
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
brief of 2026-12-09, needed by "each is new"), `hypothesis.md` without its examples column (its "In prompts" rule: the examples are findings of 2026-12-09),
`trading_principles.md`. Nothing about the pipeline.

**Checks in code** (they refuse only an answer they cannot read, and send it back with the reason, up to two times):
- refused: no JSON object; a verdict that is not one of the three; an `outcome_met` that names no outcome of the plan
  and is not `none`; a child missing one of `aspect`, `statement`, `if_true`, `if_false`, `test_kind`, `rests_on`, or with an
  aspect or test kind outside their lists.
- fixed, never refused: case, spaces and markup in the verdict, the outcome id (`"E3 (mixed)"` → `E3`, `"outcome 2"` →
  `2`), the aspect (`data_drawn` → `data drawn`) and the test kind; `outcome_met` `none` with verdict other than `open`
  → `open` (the definition: no outcome met, open); a verdict other than the plan's `verdict` for the outcome met → the
  plan's (written before the test); more than 3 children → the first 3; `id`, `parent`, `source` and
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

**Status: passed (2026-12-10).** Run 3 (prompt v3): 6 of 6 verdicts, 2 of 3 expected new hypotheses. Run 4 (the
designer's shapes, `hypothesis.md` without its examples column, which leaked into runs 1-3): 6 of 6 outcomes met and
verdicts, 2 of 3 new hypotheses; H004's 3+-bar exception missed in all 4 runs. 2.65 USD for the 25 calls of 4 runs
(`validation/reading.md`). H004 came out
`rejected` by outcome 2, not `open` as said before: the plan names reading (i) primary, and on it outcome 2's "or under
5 points" holds (-3.5); the reading is the closer one.

## Open
Settled by the designer (2026-12-10, `../README.md`, `../../common/comparison.md`, `../../common/hypothesis.md`): an
expected outcome is `{"id", "rule", "verdict"}`; with several splits a rule names its reading; a child rests on its
parent's result in `rests_on` (no `reason` field); a cut added after the plan never moves the verdict; the campaign's
other hypotheses are pasted. Nothing open.

## What this step does not do
It does not plan or run a test, challenge its own verdict, choose the next hypothesis, or change anything that trades.

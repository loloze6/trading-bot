# An idea's category, recorded: a field of every result, like its box

(Shared definition. **Status: in force since 2026-11-30 (topic 59, B24; built, `runs/B24_BUILD_RUN.md`: the recorded
category equals the census's for its 1,474 ideas, 0 differences; awaiting the designer's proof).** Topic 59. The operator,
2026-11-30: "Categorization of the ideas proven and/or profitable: yes. Using that as a new metric (crossed with our
regime box): yes." It records the category `idea_category.md` defines (accepted 2026-11-30); it adds no question,
value or classing rule.)

## Business objective, one question
**What kind of idea is every tested strategy, written once where its result is, so that any reading can cross results
with categories without classing the ideas again?**
Why: today the category exists only in a census made by hand (`topics/57_review/b21/census.py`, `ideas.csv`, 1,474
ideas); no step, record or portfolio file carries it, so the question "which categories does the portfolio earn
from, and which hold its weak windows?" needs a new census each time.

## What is recorded
**An idea's category record: its value for each of the five questions and the signal's form, as `idea_category.md`'s
rules class it, from the idea's config.** Fields: `information`, `source_of_return` (each the exclusive combination,
for example "price + calendar"), `compared_with`, `horizon`, `method`, `signal_form`, `hold_hours`, and `classing`
(the version of the components' classing it was read with).

## The one rule, and where it lives
| What | Before (2026-11-30) | Now |
|---|---|---|
| The classing of the bot's components (by hand, from each class's docstring and catalogue row) | `topics/57_review/b21/components.csv` | **moved** to `common/idea_category_components.csv`, unchanged |
| The calculation (an idea's category from its config and bar) | `census.py`, `class_idea` | **moved** to `common/idea_category.py`, unchanged; `census.py` imports it |
| When it is written | never | **by step 3's code, when it writes the config** (`03_test_plan/helper/make_test_plan.py`, after `add_side` and `add_regime`: the components are final there), as `03_test_plan/<run>/plans/<id>_category.json` beside `<id>_config.json`; a refusal that removes the config removes it too |
| Who reads it | nobody | `run_idea`'s row (`table.json`, field `category`; and `in_kinds` in a run given kinds of idea, `direction.md`), the common record's result (`orchestration/common_record/<run>/<id>.json`, field `category`), the portfolio's analysis |
- **Ideas tested before:** their category is computed by the same function from their stored config when a reader
  needs it (the analysis, a census). **The earlier runs' files are not rewritten** (a run's files are its record,
  as for the earlier ideas' sides, `target_box.md`).
- **A component with no classing row** (a class built after the classing): its questions read **"unclassed
  component"**, and the record says which class. Visible, not refused.
- **Every new component gets its classing row** (the operator, 2026-11-30): the `components` step's model gives it, on
  a `classing:` line of a built answer (the questions' words pasted from `idea_category.md`); code checks each value
  against its fixed list (a value outside it is refused and asked again, as a catalogue row with the wrong columns
  is) and writes the row with the class, the catalogue row and the spec, undone with them when a check fails
  (`components/helper/build_component.py`, `classing_of`, `with_classing`).
- **A book whose run holds no plan of its own** (`paying_rerun_run`): its category is read from the plan its common
  record names, else from the config its backtest record ran (the analysis, `category_of`).
- **Why at step 3:** the category is a property of the idea as it will be tested (its config), known before any bar
  is read; it is the place where the box's regime and side are written into the config too.

**Why this cannot leak:** it reads a config, never a result or a bar.

## What this definition does not do
It does not change the five questions, their lists or the classing rules (`idea_category.md`), nor class an idea from
its text: an idea is classed by what its config computes.

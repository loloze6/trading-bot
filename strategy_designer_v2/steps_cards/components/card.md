# Step card: components (2026-11-17; validated 2026-11-18: `validation/reading.md`)

A step outside the chain of steps 1 to 7: it does not test an idea, it gives the bot the measures step 3 lacked to
test one. `loop` calls it on its own (see "When it is called"). It changes `trading-bot/` (shared code) under the
operator's standing go (2026-11-17): a component built through this card, its checks and its proof passed, may be added
on the working branch; merging into master stays the operator's go, with the build record (CLAUDE.md).

Its card has sections a step card usually has not ("When it is called", "Unblocking"): like `loop`, it is called by
another function and changes what that function does next.

(Sections adapted from `../HOW_WE_DESIGN_A_CARD.md`: no "Done when", its content (the checks and the status) is under "Validation (once, while the card is designed)".)

## Business objective, one question
Which components must the bot gain so that the ideas waiting for them can be tested?

**Establish, for each wish step 3 wrote in a run, whether the bot already has the measure, can gain it, or cannot; add
the component when it can; so that the blocked ideas are unblocked and the run goes on.**

## Input
One wish at a time, closed book:
- **the wish:** one line of a run's `03_test_plan/<run>/plans/COMPONENT_WISHLIST.md` (its name, what it computes, from
  which bar columns, how its value grows, which part of the idea it measures), with its plan id;
- **the catalogue as it stands** (`03_test_plan/helper/reference/component_catalogue.md`), with the components built
  earlier in the same call of the step;
- **the component contract** (the base class `SubStrategyComponent`: `update`, `is_ready`, `get_required_periods`,
  `raw_value`) and one existing component as the worked example.

## Output
One answer per wish: **built**, **exists** or **cannot build**. For built: the class (or the setting added to an
existing class) in `trading-bot/strategies/strategy_components.py`, its hand computation test, its catalogue row. For
every answer: one line in `components/INDEX.md`.

## What a wish is
**A wish is what step 3 wrote when it refused an idea as missing-components: one measure a part of the idea needs and
the catalogue does not give.** An idea's refusal holds one wish or more (brief 012's ideas: a volume measure and a wick
measure).

## What a component is
**A component is one measure of the market, computed at a bar's close from the coin's own bars (or a feed) up to that
bar, that a config can use as a forecast source or in a regime rule.** Five rules:
1. **One measure, named by what it measures**, never by the idea that asked for it. Two wishes for the same measure get
   one component. The same quantity against another base, window or statistic is the same measure: one component, the
   base a setting (operator, 2026-11-17: the more standard and reusable, the better; exercise 1 built the lower wick
   over the range and over the price as two classes, merged into `LowerWickComponent`). A measure's mirror (its
   negative, or 1 minus it) is the same measure: exists when a config step gives it exactly (`negate` gives the
   negative; `standardise` divides by the past mean size without centring, so nothing gives 1 minus it), otherwise a
   setting on the same component (exercise 2: the share of bars with RSI below its midline, `side: below`).
   The rule applies when a component is built; components already built are not merged afterwards (operator,
   2026-11-19: three fewer catalogue rows did not pay for rewriting shared code and finished plans; the four
   "share of a move made by its largest bars" components of brief 016 stay as built).
2. **A setting is added only when a wish needs a value the component does not have, and that value changes its
   output on real data**; its default keeps the component's output as it was. A setting that changes nothing on real
   data is not added: the answer is exists (exercise 2: where an RSI of exactly 50 counts). One setting per purpose:
   two ways of doing one job (two ways to centre a value) are one setting with one value per way (operator,
   2026-11-17; exercise 3: `centred` and `log` on `VolumeRatioComponent` became `form`).
3. **Graded**: its value grows with what it measures (step 3 refuses an on/off forecast).
4. **A value on every bar of real data once warm**; no value (NaN) only where the data itself is missing (topic 77),
   or where the measure is undefined because the activity it is measured against was zero on that day: a share of a
   day when nothing traded (0/0), the log change of an open interest that was zero (topic 81, the operator,
   2026-12-21). The component then says why: `debug_info["reason"] = ZERO_ACTIVITY` (`strategy_base.py`).
5. **No lookahead**: the value at bar t uses only rows up to t; its docstring carries the "why this can't leak" note.

## The three answers
- **built:** no component gives the measure; the model writes it (a new class, or a setting on the class that gives the
  nearest measure), and it passes every check in code.
- **exists:** a component, with given settings, already gives exactly the measure. Nothing is built. It is also a
  finding on step 3, which should have found it: recorded in the line; fixed in step 3 if it repeats.
- **cannot build:** the measure needs data not in the coin's own bars or feeds, or the model does not know how, or its
  code still fails the checks after three attempts. Nothing is added; the idea stays blocked. Its index line holds the
  reason, so the wish is not asked again on every call; **a limit of the data is asked again once what the data gives a
  component changes** (below); any other reason: the operator decides what to do with it.

## A limit of the data (session E, 2026-12-18; the gap found by the funding run, 2026-12-17)
**A "cannot build" is a limit of the data when the rows a component is given do not hold what the measure needs**
(`../common/data_available.md`, "What the data gives a component"); otherwise it is a limit of the method (the model
does not know how, or no answer passed the checks). **The one rule: a limit of the data is asked again, once, when what
the data gives a component has changed since the answer.**
- The model says which (its answer's `limit: data | method`; a missing line reads as method, not refused). Code writes,
  on a limit of the data, the version of what the data gives (`lib.data_version`) at the end of the index line:
  `cannot build: <reason> [a limit of the data; data version <12 hex>]`. A failed build is a limit of the method.
- `wishes.open_wishes`: a wish is open when it has no line, **or its last line is a limit of the data at another
  version than today's**. The next call answers it again: a new line (the last line wins), so one call per change.
- **Why:** on 2026-12-17 the funding run's 5 wishes were answered "cannot build" because a daily bar held only the
  day's last hourly funding rate; the bot's data code was fixed the same morning (`93fdec8ce4a`), and the card gave no
  way back: the designer removed the 5 lines by hand (`67ebb8b8664`) to have them asked again; all 5 then existed.
- **Options weighed:** (A, kept) the code's version and the model's word; (B) every "cannot build" asked again on every
  data change: no model word, but calls for method limits a data change cannot help; (C) the information set
  (`data_available.md`, topic 61) as the version: it did not change on 2026-12-17 (the column was there, its value per
  bar changed), so it misses the case that showed the gap; (D) by hand, as today: the operator's or a session's act each
  time.
- **Cost:** a change to the data code that gives a component nothing new asks those wishes once more for nothing.
- **Before 2026-12-18:** the index's lines carry no version; they are not asked again by this rule (unchanged).

A measure that combines components in a way the config cannot (the config averages components, it does not multiply
them) is a measure like any other: built as one component.

## The index line
`components/INDEX.md`, one line per wish answered, for every run:
`<run> | <plan id> | <wish name> | built: <Class> {<settings as JSON>} | exists: <Class> {<settings as JSON>} | cannot build: <reason>`
- For: what each wish became, and which wishes are still open.
- Used by: `select_next` (which blocked ideas are unblocked), `run_idea` (`wishes.unblocked`: step 3 called again),
  `loop` (`wishes.open_wishes`: when to call this step), the operator.
- Without it: a wish is answered twice, or a blocked idea is never unblocked.

**Still open** = the wishes in the runs' wish lists with no line in the index, or whose last line is a limit of the
data at another data version ("A limit of the data"): computed by code when needed, never
written by hand. The runs' wish lists are never changed: they are the runs' record.

## When it is called
**By `loop`, on its own**, between two ideas (after an idea's step 7, before `select_next` chooses the next one;
nothing is running then):
- **every 10 turns** of the run since the step was last called (counted from the run's own files, so restarts and
  resumes count right);
- **before the loop stops for "no candidate left"**, when the run has open wishes: what it builds can give the loop
  candidates again.

It answers **the open wishes of the run in progress**: the wishes step 3 wrote for that run's ideas (the brief's ideas
and the lines' ideas, every idea the run tested), not yet in the index. Its cost counts in the run's budget.

**By the operator**, naming one or more runs: their open wishes (for example the wishes of runs made before this step
existed).

## How to call it
One command, the same for `loop` and for the operator:
```
python3 components/helper/build_component.py --runs NAME_run [NAME_run ...] --python VENV_PYTHON [--model MODEL]
VENV_PYTHON components/helper/build_component.py --runs NAME_run [NAME_run ...] --list
```
- The environment (`common/pinned_environment.md`, E16, 2026-12-02): the helper runs only on the pinned venv; started with another Python and `--python VENV_PYTHON`, it starts again on the venv, so every step it starts with its own interpreter runs there too; with no `--python` (a helper that takes none) it refuses.
- `--runs`: the runs whose open wishes are answered (`loop` passes the run in progress).
- `--python`: the venv that runs the checks.
- `--model`: the model (default `claude-opus-5-5`).
- `--list`: prints the open wishes of those runs (run, plan id, wish name), the answered ones with their answer, and
  the count of open wishes, with no model call and nothing built.
Called again, it answers only the wishes still open: a wish with a line in the index is not asked twice, unless its
line is a limit of the data and what the data gives a component has changed since ("A limit of the data").

## Unblocking
**An idea refused as missing-components is unblocked when every wish of its refusal is answered built or exists, and
the catalogue has changed since the refusal.** `select_next` then counts it as a candidate again, and `run_idea` calls
step 3 again for it: its new answer replaces the refusal (the refusal stays in the journal). An idea with one wish still
open, or answered cannot build, stays blocked.
- **Why the catalogue must have changed:** step 3 writes the catalogue's version in each plan's header. A refusal
  written with the catalogue as it is today would come back the same: step 3 missed a component it had (a finding on
  step 3, in its index line). Without this, such an idea would be unblocked and refused again without end.

## Checks in code (each build)
The same for every component, by a standard harness the model does not write (`trading-bot/tests/component_harness.py`):
- not ready before `get_required_periods()` rows, ready at it;
- the model's hand computation, which uses only the rows up to bar t, matches the class on several bars and settings
  (no lookahead is by construction: the engine hands a component the rows up to bar t only; this check makes sure it
  reads the right ones);
- on every cached coin's real data, a value on every bar once warm;
- the engine runs it in a config, and the config validator accepts it, as a forecast source and in a regime rule;
- every class in the file has one catalogue row, and the catalogue's class count is the file's;
- **a built class has its row in the components' classing** (`common/idea_category_components.csv`; the operator,
  2026-11-30, topic 59): the model's `classing:` line, each value from `common/idea_category.md`'s fixed lists, checked
  by code (`classing_of`), written with the class and undone with it (`with_classing`); so every new idea's category
  (`common/idea_category_record.md`) can be read. **One row per class** (2026-12-03, after night20261203's r03 replaced
  two classes' rows): a new class adds its row at the end; a class given a new setting keeps its row as it is (its
  counts, direction and words), and what the new setting changes is written as a rule on that setting in the row's
  per-setting columns, as the file's format does (`side=up:+1` in `direction_by_setting`; `information_by_setting`;
  `source_by_setting` when the row's source is "by setting"); the file is written with LF line endings, like every
  other text file of the cards;
- a class given a new setting: its output at the old defaults is unchanged on real data, and its output at the wish's
  settings differs, on real data, from the output without the new setting (rule 2);
- **the bot's suite passes** (every existing component's and the engine's tests).

**The proof that nothing that runs today changes** is these checks: a new class is used by no plan, and the build
changes no other class (it appends its own class, or replaces it); a class given a new setting keeps its output at its
old defaults on every coin's real data (the check above), so the plans that use it give the same files. No backtest is
rerun: a fixed backtest uses none of the classes a build touches, so it showed only that the module loads and the engine
runs (the harness shows both), and its stored record went stale with every engine change the operator made (2026-11-19:
after the 1-day hole rule, every build failed it and 4 wishes were wrongly answered cannot build; the operator: removed).

A failed check goes back to the model with its output (up to three attempts); then the answer is "cannot build".

**A build cut short** (a restart while its checks run) is undone at the step's next start: before writing, a build saves
the three files as they were in `components/build_in_progress.json` (not committed), removed once the build is kept or
undone. A note found at the start puts the files back, adds a journal line "a build cut short: undone (<class>, started
<time>)" with the cost spent so far, and is removed; the wish has no index line, so it is answered again (2026-11-19,
after a restart left a class, its row and its spec in the shared files).

## Storage and naming
```
components/
  card.md                this card
  INDEX.md               one line per wish answered, every run
  journal.jsonl          one line per wish: run, plan, wish, answer, USD, seconds, attempts (and per build cut short)
  build_in_progress.json while a build runs only: the three files as they were (not committed)
  helper/
    system_prompt.md     the instructions
    build_component.py   one call per open wish; writes, checks, keeps or undoes; the index and journal lines
    wishes.py            the wishes, their answers, the open ones, the unblocking rule (used by select_next, run_idea)
    test_components.py   the tests of this code (a fake model call)
  builds/<class>/        per component built: answer.md (the calls' answers, then "checks:", the checks' output and the bot's suite)
  builds/not_built/<run>/<plan>/<wish>/answer.md   per build tried and undone
  validation/reading.md  the validation (exercises 1 to 3 and the second night)
(in trading-bot/: the class in strategies/strategy_components.py; its spec, the settings and the hand computation, in
 tests/built_components/<class>.py; the standard checks in tests/component_harness.py, run on every spec by
 tests/test_built_components.py; its row in step 3's catalogue)
```

## The AI
- **Closed book**, one call per wish: the wish, the catalogue, the contract and the example are pasted into the call.
- **The model** reads the wish against the catalogue, gives one of the three answers, and for built writes the class
  and one hand computation. Every other check is code, so the model never writes the test that judges it.
- **Model:** Opus (exact formulas, code). **Cost:** about 0.12 USD and a minute a wish; a build about 1.5 minutes, most of
  it the bot's suite (86 s measured, 2026-11-19; about 3 minutes before the proof backtest was removed that day).

## Quality criteria
- One component per measure: no two components for the same measure.
- An answer the catalogue proves: exists names a class and settings that give exactly the measure; built adds what the
  catalogue lacks.
- A built component passes every check, so nothing that runs today changes (see Checks in code).
- A cannot build names what is missing.

## Fixed inputs for the iterations
The open wishes after volume_run: a past high or its break, RSI's time above or below its midline, a price-RSI
divergence, a bar's wick or place in its range, a move held over the next bars, a mean of several bars' volume against a
longer mean, a scaled move times its volume ratio, volume against the median of the bars before t. And the wishes
`VolumeRatioComponent` answered, which must come back as exists.

## Variants compared
Opus only; a Sonnet variant was not compared (not needed: every build passed its checks).

## Who judges the output
Code judges each build (the checks). The operator judges the card's validation.

## Validation (once, while the card is designed)
On the fixed inputs, twice in a row:
- **quality of the components:** every built component passes every check;
- **standardization:** one component per measure, named by it; the same docstring and checks for every component; the
  answered wishes come back as exists;
- **unblocking:** the blocked ideas are rerun; count those step 3 now plans.
Status: **validated** (`validation/reading.md`): quality, standardization and unblocking met over three exercises and the
second night.

## What it changes elsewhere (each in its own card)
- `loop`: the two calls (every 10 turns; before stopping for no candidate; never twice without a turn between); its
  spend counts the calls.
- `select_next`: an unblocked refusal is a candidate again.
- `run_idea`: step 3 called again for an unblocked idea.
- step 3: the catalogue's version in each plan's header (code only).

## Proof of the build (2026-11-17)
- Tests: this step's 6 (16 on 2026-12-21), loop's and select_next's new ones; the cards' suite passes (57); the bot's suite passes (1,518,
  with the harness run on `VolumeRatioComponent`, the first spec, which passes every check, real data included: 19
  coins, 13 s).
- Nothing that runs today changes: `select_next`'s ranking of all 11 runs, old code against new, is identical (426
  lines); the proof machinery run once: 588 files identical, the bot's suite passes (2 minutes).
- Not run yet: a real call of the step (its validation, on the 57 open wishes of the 11 runs).

## Change of 2026-11-19: a build cut short; no proof backtest (operator's go)
- Tests: 3 new (a failed build undone with no note left; a kept build with no note left; a build cut short undone at
  the next start, with its journal line), the proof's comparison test removed; the cards' suite passes (87).
- Real builds on the real shared files: `TopGainsShareOfRiseComponent` rebuilt as it is: kept (every check, the bot's
  suite 1,559 passed), 86 s, files identical to git; the same class with its default changed: refused by the defaults
  check (output changed on every coin), 15 s, files put back; a new class killed during its checks: the class, its row
  and its spec left in the shared files with the note; the step's next start: files identical to git, the note
  removed, one journal line.

## Two runs in parallel changing the same existing class (proposed 2026-12-03; **decided 2026-12-04 by the operator: rule A, extended; built in `night_merge`, its rule 8**)
What happened: night20261203's r02 and r03, in parallel, each added a setting to `FallCloseLocationComponent`. By luck
it was the same setting (`side`, "down" default, "up" its mirror) with the same formula, so the two versions were
combined by hand into the one already merged and proven (every config's output unchanged, each run's own configs
giving the outputs its run recorded: `../runs/NIGHT_MERGE_FIXES_RUN.md`). Next time the two settings may differ.

| Rule | How | For | Against |
|---|---|---|---|
| **A. At the merge, the earlier version stands and the later run is checked against it (recommended)** | `night_merge`, on a class both sides changed: keeps the version already merged, then compares, on real bars, every config of the later run that uses the class with that version against the run's own (`runs/night_merge_fixes/same_output.py`, made a helper); all equal: merged, the later run's setting is answered again as an open wish (rebuilt on the merged class by the next components call); any difference: the merge stops for the operator | no gate on the runs; the common case (the same setting, or a setting the later run's configs do not use) merges by itself; the proof is the one used today | a few minutes per such merge; when the later run's configs depend on its own version, the operator decides (its ideas rerun) |
| B. Refuse while another run is in flight | the components step answers cannot build for a change to an existing class while another loop run of the campaign holds a slot | never two versions | a gate; blocks ideas for a whole round; the step must read the campaign's journal |
| C. A change to an existing class goes to a new class | the step builds `<Class>V2`-like classes instead of settings | no conflict ever | breaks rule 1 (one component per measure), duplicates the catalogue, rewritten later by hand |

Recommended: A: it keeps rule 1 and adds no gate; it makes today's hand resolution the rule.

**Decided (the operator, 2026-12-04, "go for 1 and 3"): A, with the extension the second case showed**
(`../runs/NIGHT_MERGE_R01_LOWERWICK_RUN.md`, "Step back": taking the earlier version alone would have dropped r01's
`exclude_current`). The version already merged stands, unless one side's class reads every setting of the other: then
that class is kept, if on real bars (the daily files of every non-final coin) it gives, for every config of both
branches that uses the class, the values that config's results were computed with (the class before both for the
configs from before, each run's class for its own configs: the hand proofs' comparison; the literal "each side's class
on every config" would stop the FallCloseLocation case on last-digit differences, for the operator to confirm); the two
specs' `SETTINGS` are joined. Any difference, or neither side reads all the settings: the merge stops
for the operator, as before. Built as `../orchestration/night_merge/card.md` rule 8; proof
`../runs/MERGE_MECHANICS_BUILD_RUN.md` (both real cases replayed by rule to the class the hand resolution kept). No
open wish is re-asked: the kept class already reads both runs' settings.

## Open
- Open (found 2026-12-21, not decided): a wish whose name holds " | " is never read as answered. `wish_name` keeps
  what step 3 wrote before the first colon, which can hold " | " (`DownDayVolumeFadeRatio (...) | measures`);
  `wishes.answers` splits an index line on " | ", so its line (`INDEX.md`, `night10_fallcalmlong_run`, plan 089-03)
  reads as another wish: the wish stays open, is asked again at each call for that run, and the plan is never
  unblocked.

## What this step does not do
It does not test an idea, choose which ideas to run, change a component's output at its defaults, or change how the
config combines components.

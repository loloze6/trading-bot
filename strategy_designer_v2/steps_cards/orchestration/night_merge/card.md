# night_merge: the night sessions' branches merged by one tested procedure

(Function card. Sections adapted from `../../HOW_WE_DESIGN_A_CARD.md`: no AI, so no prompt, model or variants; the
rules by file stand where an output's fields would.)

## Business objective, one question
**After a night of parallel research sessions, how are their branches brought into the working branch so that nothing
a session found is lost, nothing is invented, and the result is checked before anyone builds on it?** (next steps 3g;
the operator, 2026-11-24: "continue on our main topic")

Why: night 6's morning merge first used a line-set union. It broke `strategy_components.py` (repeated lines dropped,
classes mixed), and it left the component catalogue stating its class count twice (119 and 117), a fault step 3's model
read until 2026-11-24.

## Input
The names of the night's branches, in the order to merge; the working branch checked out with a clean tree; a venv
(the register's rebuild, the tests).

## Output
One merge commit per branch on the working branch (or the merge stopped, with what stopped it); the similarity
register rebuilt over every book, in its own commit; then the portfolio update (`../combine/helper/update.py`,
`common/data_use.md` step 10: a new version and its analysis, in their own commit, only when the list of candidates, the rules in force or a candidate's common record changed); the brief numbers used twice; both test suites' results. Nothing
is pushed.

## What a merged night is
**Every session's work kept as that session wrote it, in one branch: each file a session changed carries that change;
a file two sessions changed carries both changes, or the merge stops and says where.** The procedure never chooses
between two sessions' versions of the same thing, with one exception decided by the operator (rule 8, 2026-12-04):
an existing component class both sessions changed, when one version reads every setting of the other and is proven to
give the other's values on every config that uses it; that version then carries both changes.

## The rules, by file
Git merges every file it can. A conflict is resolved by the rule of its file; any other conflict stops the merge
(`git merge --abort`) and is reported. One rule applies before git's result is kept, conflict or not: rule 9.

9. **An index of records** (every `INDEX.md` whose lines are `key: text`, one per record, after a `#` header; both
   sides changed it since their common ancestor; a version's index excepted, rule 7; 2026-12-06, topic 64): merged
   record by record. From the common ancestor, each side's records added, changed or removed; a record both sides
   changed differently stops the merge (no guess); records in key order when this side's are, else this side's order
   then the other side's new records. An `INDEX.md` that is not one line per record (a line without `key: `, a key
   listed twice) follows the rules below.
   - For: `data-hourly-9-coins` (2026-12-05, `../../runs/DATA_HOURLY_9_COINS_RUN.md`): it and the stable-bars sample
     both rewrote records of 7 indexes (`common/backtests`, `verdicts`, `checks` of two runs, and
     `common_record/INDEX.md`); git merged them without a conflict and kept the old and the new line of 5 records.
   - Without it: an index gives two different answers for one book, silently.

1. **The components file** (`trading-bot/strategies/strategy_components.py`): three-way, class by class (each top-level
   class or function a block). A block one session changed takes that version; a block both changed differently stops
   the merge; the other session's new classes come after this one's.
   - For: two sessions building components the same night (night 6: three sessions, four builds, one an existing
     class's new setting).
   - Without it: a line merge interleaves two new classes that share lines (`pass`, docstring lines).
2. **The files sessions append to** (the component catalogue, the component index and journal, step 1's brief index,
   the common records' index `orchestration/common_record/INDEX.md`, added 2026-12-04: loop20261203b_r01_run's merge
   stopped on it, `../../runs/NIGHT_MERGE_R01_LOWERWICK_RUN.md`):
   three-way, line by line. Lines both sessions inserted at the same place are all kept, this session's first; the
   same change made by both is kept once (night 8: two sessions took the same catalogue fix); lines both changed
   differently stop the merge.
   - For: every session adds rows; few edit the same row.
   - Without it: a session's rows lost, or two versions of one line kept (the catalogue's two counts).
3. **The catalogue's class count:** derived, never merged: recomputed from the merged components file.
4. **The components' classing** (`common/idea_category_components.csv`, 2026-12-03): one row per class, keyed by its
   class. A row one side added or changed takes that side's; a row one side removed (the other unchanged) goes; the
   other side's new rows come after this side's. A row both sides changed (a class both extended, or both added) is
   merged column by column: the per-setting columns (`*_by_setting`) as the union of both sides' rules, every other
   column three-way; a column both changed differently stops the merge. Written with LF line endings.
   - For: night20261203, r04's merge stopped on it (a conflict no rule covered): two runs each added rows and
     rewrote the file's line endings.
   - Without it: every night whose runs build components stops at this file.
5. **The register's books** (`register/books.json`): merged by key; a book both sessions changed differently stops the
   merge.
6. **The register's derived files** (every file under `register/` but its inputs: the books, `held.json`, the returns;
   that is the pages, `matrix.csv`, the comparisons): rebuilt once at the end (`ideas_similarities_check.py --all`,
   which first makes a book that is no longer a book of the register leave: `common/regime.md`, "A result of the regime
   in force").
   `held.json` is a decision (the held books): a conflict on it stops the merge.
7. **The portfolio's versions and their analysis** (the version folders `combine/portfolios/v<N>/`,
   `portfolio_analysis/v<N>/`, and their `INDEX.md`; 2026-12-03, narrowed 2026-12-04): the merge's, never a branch's.
   The code and cards beside them (`portfolio_analysis/helper/`, `card.md`) merge as any file: on 2026-12-04 the
   first, wider rule dropped the integration branch's analysis code (a test then failed) and was narrowed. A branch's changes there are not taken (this side's files kept, the branch's added files
   removed); `update.py`, called after the register's rebuild, builds the version from every candidate merged.
   - For: loop20261203b, every run built its own "v9" on its branch (`run_idea` calls `update.py` after a common
     record), four different v9s; r03's was merged first and the next would conflict on it. A version must be built
     on the union of the candidates, which only the merge sees.
   - Without it: a run's version, built on its own candidates only, enters the working branch, and every later run's
     merge stops on the same version name.

8. **An existing class both sides changed differently** (the components file, its catalogue row, its spec
   `trading-bot/tests/built_components/<Class>.py` and its build record `components/builds/<Class>/answer.md`; decided
   by the operator 2026-12-04, `../../components/card.md`, "Two runs in parallel changing the same existing class").
   The words:
   - *the settings a class reads*: the names its block reads (`parameters.get("...")`; the components step's
     `component_harness.old_params`);
   - *the configs that use the class*: every parameter set a `*_config.json` gives it (strategy and regime components),
     on this side and on the branch, and the class's defaults `{}`. *From before*: those the two sides' common
     ancestor already had, and `{}`; *a side's own*: those only that side added (each run's own configs);
   - *the values a config's results were computed with*: the class before both changes for a config from before; that
     side's class for a side's own config;
   - *the same values*: on the daily bars of every non-final coin (`common/coins.md`; the final coins never), the value
     each bar gets from the rows up to it, exactly equal (or both empty), or the parameters refused by both.

   The rule: the version already merged (this side's) stands, unless one side's class reads every setting of the
   other side's: that class is the candidate (this side's when both read the same settings). The candidate is kept if,
   for every config that uses the class, it gives the values that config's results were computed with (nothing a
   session found is lost). Then the other side's version of the class is read as the kept one's: its block and its catalogue row before
   rules 1 and 2 run, its classing row after rule 4 (the kept side's row, its per-setting rules joined with the
   other's: r02's build had rewritten the row, a defect of the components step fixed 2026-12-03); the spec is the kept
   side's (its hand computation), its `SETTINGS` the union of both sides' (the kept side's first); the build record
   keeps both builds' records (this side's, then the branch's under a heading). Any difference, or neither side reads
   every setting of the other: the merge stops and reports the class (as before) and why. What the merge prints and its
   commit message name the class and the side kept.
   - For: night20261203, r02 and r03 both added `side` to `FallCloseLocationComponent` (same settings, same values:
     r03's, already merged, kept); loop20261203b, r02 added `base_period` to `LowerWickComponent` and r01 `base_period`
     and `exclude_current` (r01's reads both: kept). Both merges stopped and were solved by hand, each with a one-off
     script and proof (`../../runs/NIGHT_MERGE_FIXES_RUN.md`, `../../runs/NIGHT_MERGE_R01_LOWERWICK_RUN.md`); this rule
     replays both to the same class (`../../runs/MERGE_MECHANICS_BUILD_RUN.md`).
   - Without it: every time two runs in parallel extend the same class the campaign stops until a hand merge (twice
     in two nights); taking the earlier version alone would drop the later run's setting.
   - Why "the values its results were computed with" and not "each side's class on every config" (the wording of the
     go): r02's `FallCloseLocationComponent` computes the same quantity in another order and differs from the class
     before both, and from r03's, in the last digits (at most 1.6e-11 relative, about half the bars) on the configs from
     before, the defaults included; no result was ever computed with r02's class on those configs (r02's results are
     its own configs', on which r03's class gives exactly r02's values). Read literally, the rule stops that case; read
     so, it merges it with the class the hand resolution kept, as the hand proof did. The operator's to confirm
     (`../../runs/MERGE_MECHANICS_BUILD_RUN.md`).

**Checked on every file a rule resolved:** every line of each side kept as often as that side has it (unless the other
side removed it); no line more often than the two sides' additions allow; the components file parses and defines each
class once.

## Storage and naming
Nothing of its own: git's merge commits ("Merge night branch <name> (night_merge: <n> conflicts resolved by rule)") and
the register's rebuild commit, then the portfolio version's commit ("Portfolio version built after the night merges
(combine/update.py), and its analysis") when one was built. What it prints is the morning's record (the reading quotes it).

## How to call it
```
python3 strategy_designer_v2/steps_cards/orchestration/night_merge/helper/night_merge.py BRANCH [BRANCH ...] --python VENV_PYTHON [--no-tests]
```
- The environment (`common/pinned_environment.md`, E16, 2026-12-02): the helper runs only on the pinned venv; started with another Python and `--python VENV_PYTHON`, it starts again on the venv, so every step it starts with its own interpreter runs there too; with no `--python` (a helper that takes none) it refuses.
A branch is fetched from origin when it is there, else taken locally.

## Checks in code
A clean working tree before it starts; each rule's faults (above); a merge with any fault is aborted, the branches
merged before it stay merged.

## Proof (2026-11-25)
**Rule 9 (2026-12-06, topic 64):** the merge of `data-hourly-9-coins` replayed with `merge_branch`: from the commit
before it (`ca26bc3b90d^1`), the branch's head `bd873905b36`, against the hand merge `ca26bc3b90d` (whose 7 indexes git
had merged with a record's old and new lines, then repaired record by record by hand). 0 faults, 0 conflicts; the 10
indexes both sides changed equal the hand merge's, and the whole tree equals it (`git diff` empty). Tests: 21 of 21
(`test_night_merge.py`, of which 3 for rule 9).

Night 6 replayed (`../../runs/NIGHT6_RUN.md`): from the commit before its morning merge (`36d54fd8e6`), the four
branches in the same order, against what was committed after the hand repair (`9aac1cb3e5`). The four branches merged
by rule (0, 8, 10 and 6 conflicts); register rebuilt over 336 books; brief 031 reported used by 4 briefs; cards 141
tests and bot 1665 passed, as that morning.
| File | Replay against the hand repair | Why |
|---|---|---|
| `strategy_components.py` | identical | |
| the register's pages and `matrix.csv` | identical | |
| the catalogue | the replay states the class count once; the hand repair twice (119 and 117) | the defect of night 6's merge |
| `books.json` | the same 336 books, each entry identical; another order | this side's books, then the other's |
| the 336 comparisons | the nearest relative identical in all; numbers differ at most 2.5 % (relative) | built from the returns kept locally, which differ between the two machines; not the merge |
| ZEC hourly data, the P7 files | absent | committed on the branch around the merge, not part of it |

Two defects of the script found by the replay and fixed before it passed: the register's derived files (`matrix.csv`
first stopped the merge) and the catalogue's count placeholder.

## Done when
Its tests pass (`helper/test_night_merge.py`, 21 on 2026-12-18) and the night 6 replay gives the hand-repaired files apart from the
differences named above. Status: met 2026-11-25.

## Open
- **Open (found 2026-12-21, not decided): rule 8 reads the old final group.** The code keeps its own copy of the final
  coins (`night_merge.py`, `FINAL = ("XLM", "SOL", "DASH", "UNI", "LINK", "FET", "SHIB")`, the draw of 2026-11-26), not
  `common/coins.py`'s (`FINAL`: ICP, CVX, QNT, MANA since 2026-12-18): rule 8's values are read on today's 4 final
  coins and skip those 7 portfolio coins. The same copy is in `live_preparation/sizing_factors_proof/drive_components.py`.

## What this function does not do
It does not renumber briefs used twice (next steps 3e: it reports them), push, or merge into master.

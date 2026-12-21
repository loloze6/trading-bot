# Audit: orchestration, components and run_viewer cards against the code (2026-12-17)

Read-only audit. Branch `night20261218-clean-up`, head `c49cc4a729a`. Paths are from
`strategy_designer_v2/steps_cards/`. "Line" = line of the card named in the heading. Each row: a sentence that is no
longer true of the code and files today, what is true, and the evidence. A "missing from the card" list follows each
table where the code has something the card does not say.

Method: every card read in full; each helper's argparse, functions and file writes read; every backticked path checked
on disk (script in the scratchpad); test counts by `pytest --collect-only`; `select_next.records()` run read-only for
today's numbers. No backtest, no model call.

Counts (rows of "no longer true" + "missing from the card"):

| Card | No longer true | Missing from the card |
|---|---|---|
| orchestration/README.md | 5 | 3 |
| run_brief/card.md | 4 | 4 |
| run_idea/card.md | 4 | 4 |
| select_next/card.md | 4 | 2 |
| loop/card.md | 5 | 2 |
| unseen_test/card.md | 2 | 0 |
| ideas_similarities_check/card.md | 5 | 2 |
| combine/card.md | 5 | 2 |
| common_record/card.md | 1 | 0 |
| forward_record/card.md | 2 | 0 |
| night_merge/card.md | 3 | 0 |
| portfolio_analysis/card.md | 2 (1 unverified) | 0 |
| regime_or_strategy/card.md | 1 | 0 |
| research_loop/card.md | 4 | 0 |
| components/card.md | 3 | 0 |
| components/INDEX.md | 3 | 0 |
| run_viewer/card.md | 3 | 1 |
| run_viewer/current_state.md | 7 | 0 |

---

## orchestration/README.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 4-5 | "One folder per function ... with the same layout as a step: `card.md`, `helper/`, ... its output for a named run in `<name>_run/`" | Several functions keep their output elsewhere: `combine/portfolios/<v>/`, `forward_record/<version>/`, `portfolio_analysis/<v>/`, `research_loop/<name>_campaign/` | `ls orchestration/combine orchestration/forward_record orchestration/research_loop` |
| 12 | `loop`: "Starts from: one idea" | A starting idea is optional; without it the loop runs the ideas already written in the run (how `run_brief` calls it) | `loop/helper/loop.py:254,265` |
| 13 | `select_next` ranks "by one score: the record of the line that wrote it / (1 + its generation)" | Candidates are ranked by group (1 brief's ideas, 1.5 follow-ups of an idea the judge says reduces the cause, 2 / 3 by the parent's difference), then by priority = score x w | `select_next/helper/select_next.py:234-244,262-263` |
| 16 | `ideas_similarities_check`: "who reads it and whether `run_idea` calls it: open (topic 41)" | `run_idea` calls it for every idea step 5 confirmed (since 2026-11-22); `select_next` reads the register (w); topic 41 says "Status: built (2026-11-22)" | `run_idea/helper/run_idea.py:336-339`; `select_next.py:104-118`; `topics/41_does-the-idea-add-beyond-its-filter.md:3` |
| 21 | `research_loop`: "built 2026-12-02 ...; **not launched**" | Four campaigns have run: `loop20261203b_campaign` (10 launches, 15 merges), `loop20261206_campaign` (4 launches, 4 merges), `night20261203_campaign` (4 launches), `loop20261203_campaign` (start, stop) | `research_loop/*_campaign/journal.jsonl` (kinds counted) |

Missing from the card:
- No row for `combine` (steps 10 to 12, `combine/card.md`) nor for `common_record` (step 9, `common_record/card.md`), though both are orchestration functions with a card and a helper.
- The reasoning layer's judge inside a run: `run_brief --need`, the judge after each backtest in `run_idea`, group 1.5 in `select_next`, the note to line 7.d (`reasoning/check/helper/in_run.py`). No row mentions it.
- `run_brief`'s row does not mention `--data-use 2`, `--target-box` or `--need`.

## orchestration/run_brief/card.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 81-83 | How to call: `(BRIEF_FILE \| --theme \| --source) [--budget] [--model] [--data-use 2] [--target-box auto \| --target-box "falling calm, long"]` | The helper also takes `--need CAMPAIGN` (described only at line 129); `--target-box` takes a "direction", parts separated by `;`: `auto`, `auto box`, `auto kinds`, a box, `source: ...`, `horizon: ...`, `lacking information: ...`, `lacking source: ...` | `run_brief/helper/run_brief.py:171-176`; `common/target_box.py:423-460` |
| 102-105 | "`auto` applies the rule (share of market days on the 25 portfolio coins / (1 + strategies whose idea names the box exactly) ...)" | `auto` first reads the last portfolio version's analysis (`portfolio_analysis/<v>/direction.json`) and takes the first box of the direction's ranking (money left / (1 + failed tries)), and also the kinds of idea; the market-share rule is used only when no direction file exists | `common/target_box.py:479-493` (`direction_file`, `ranking`, `failed_tries`; fallback `choose`) |
| 105-106 | "it writes `orchestration/loop/<run>/target_box.json` once: the regime, the side, who chose it, and for the rule its table of the twelve boxes" | The file now also holds `kinds`, `kinds_from`, `lacking`, `lacking_from`, `need_from`, `failed_from` or `box_from`, `at`; with `auto` and no box left, `regime` and `side` are null | `common/target_box.py:487-515` |
| 116 | "Refused ...: a target box that is not `auto` or one of the twelve boxes" | Refused when the value is not a direction (any of the parts above); a box different from the run's existing one is refused | `common/target_box.py:469-480` |

Missing from the card:
- Kinds of idea: `--target-box "...; source: ...; horizon: ..."` or `auto kinds` gives the run kinds; `run_idea` then writes `in_kinds` in each row (`target_box.py:443-455`; `run_idea.py:277-279`). Only `run_idea/card.md` 5c mentions it.
- Checks of `--need`: refused when `reasoning/need/<C>_run/need.json` does not exist, or when the run already serves another campaign (`reasoning/check/helper/in_run.py:35-39`). "Checks in code" (line 115-116) lists neither, nor the `--source` file check (`run_brief.py:184-185`).
- Step 1's "already indexed" answer ends the call with its reason (`run_brief.py:109,113-114`); the card names only "not researchable".
- No run has served a need yet: no `orchestration/loop/*/need.json` and no `orchestration/run_idea/*/judge/` on disk (the "--need" section reads as in use). **[Checked again by session F: true of the working branch only. On branch `v8coins_direction_run`, `orchestration/loop/v8coins_direction_run/need.json` exists and `run_idea/v8coins_direction_run/judge/` holds 24 answers: that run was started by hand with `--need`.]**

## orchestration/run_idea/card.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 45-47 | portfolio update "right after a candidate's common record ..., it calls `orchestration/combine/helper/update.py`" | It is called at the very end of the idea's run, after step 7 and the unseen test, whenever the candidate's common record exists (also on a resumed call) | `run_idea.py:379-383` (common record at `:324-332`, step 7 at `:341-367`) |
| 61-101 | "The fields of a run's row": 1 to 5c | The row and `table.md` also hold **Judge** (a column of `table.md`) and `common_record` (in `table.json`); neither is in the field list (the judge is only in the last section, line 188-189) | `run_idea.py:197-201,318,332` |
| 119-141 | Storage: the run's files | Missing: `orchestration/run_idea/<run>/judge/<rid>.json` (the judge's answers), `orchestration/common_record/<run>/<rid>.json` and `04_backtest\|05_verification\|06_profitability/<run>/common/...` (step 9), written by this function's calls | `reasoning/check/helper/in_run.py:46-47`; `run_idea.py:327-331`; `common_record/card.md:65-69` |
| 151 | "`--python`: ... (steps 4, 5 and 7 run code on the record with it)" | Also passed to the common record and the unseen test | `run_idea.py:330,376` |

Missing from the card:
- Step 9's call: in a data-use-2 run, a confirmed and profitable-enough idea gets `common_record.py PLAN --run --python` right after the judge; journal line `common_record`; row field `common_record` (`run_idea.py:324-332`). The card mentions the common record only as the trigger of the portfolio update.
- Failures: the judge, the common record, the unseen test and the portfolio update are not `required` either (a failure is journaled and the run goes on); line 52 names only step 7 lines, the chart files and the similarity check (`run_idea.py:316-317,330,376,383`).
- The judge's readers: line 7.d receives the judge's answer in its brief when the idea reduces the cause (`07_common/helper/analyse.py:353`, `in_run.note`), and `select_next` reads it (group 1.5). The card's judge section (188-189) says neither.
- The judge is not called again when its answer file exists (`done=jf.exists()`, `run_idea.py:317`).

## orchestration/select_next/card.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 40-41 | "a brief's own ideas first ... then every other candidate, by the score" | After group 1: group 1.5 (run with a need), then group 2 (w > 0.5), then group 3, each by priority = score x w (the card's own later section, line 77-86, describes groups 2 and 3) | `select_next.py:234-244,262-263` |
| 113-116 | "An idea whose plan's files cannot be written is not offered ... Until topic 46 shortens the ids" | Topic 46 is built (2026-11-23): ids keep only their lineage code; the length check stays | `topics/46_idea-ids-grow-past-the-file-name-limit.md:3`; `select_next.py:155-165,219-220` |
| 143-154 | "**Today's records** (every named run, 2026-11-16 ...)": 7.e 3/3 0.80, 7.b 2/2 0.75, ... step 2 3/0 0.20 | Today (read-only `records()`): 7.e 90 of 116, 0.771; 7.d 75 of 265, 0.285; step 2 32 of 136, 0.239; 7.b 94 of 421, 0.225; 7.g discovery 20 of 132, 0.157; 7.g 26 of 210, 0.127; 7.a 0 of 9, 0.091; 7.c 1 of 30, 0.062 | `select_next.py:66-98` run on the repository |
| 173 | "started with another Python and `--python VENV_PYTHON`, it starts again on the venv ..." | `select_next.py` has no `--python` argument (argparse: `--run`, `--top`); it must be started with `VENV_PYTHON` | `select_next.py:296-298`; `common/pinned.py` (`ensure`) |

Missing from the card:
- The status `excluded` (ideas passed in `exclude`: `loop` passes its failed ideas; `run_idea` too for 7.g's call) (`select_next.py:251-252`; `loop.py:297`; `run_idea.py:167`).
- What it prints: the records line, then the table `Rank, Idea, Line, Generation, Record, Score, Group, Parent's difference, Priority, Status`; `--top` defaults to 20 (`select_next.py:298-308`).

## orchestration/loop/card.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 14, 19 | "Input: a starting idea ... with its brief"; "the first on the starting idea" | The starting idea is optional: without it the loop uses the ideas already written in the run (as `run_brief` calls it); a new run with neither is refused | `loop.py:254,265-266` |
| 33-34 | "the run's candidates ranked by one score (the record ... / (1 + its generation)), the first is the next idea" | Ranked by group, then priority = score x w (see `select_next`) | `select_next.py:234-244,262-263` |
| 46 | "An idea confirmed with a profitable book is marked in the queue and the table ('goal reached')" | Marked only in the queue (`GOAL REACHED`); `run_idea`'s table has no such mark | `loop.py:123-136`; `run_idea.py:196-210` |
| 61 | "`select_next` ranks those ideas like any brief's: group 1" | Since 2026-11-25 a discovery brief's ideas are ranked as follow-ups of the idea the discovery was found in (line "7.g discovery", the discovery's generation added), not in group 1 | `select_next.py:221-226`; `select_next/card.md:44-51` |
| 127-131 | Storage `<name>_run/`: queue, loop.jsonl, data_use.json, target_box.json | Also `need.json` (written by `run_brief --need`, read by `run_idea` and `select_next`) | `reasoning/check/helper/in_run.py:18-19` |

Missing from the card:
- `queue.json` holds `idea, line, generation, record, score, status` only (no group, priority, w); statuses also include "not testable: its id is too long ..." (`loop.py:137`; `select_next.py:253-254`).
- `loop.jsonl` also has `stop` lines, `failed:` outcome lines, `resumed` lines and `taken` lines; line 117-118 names turns, components and discoveries only (`loop.py:182,221,247,277,284,287,313`).

## orchestration/unseen_test/card.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 72-74 | "`run_idea`, on its own, after step 7, for an idea step 5 confirmed and step 6 found profitable enough ... So `loop` and `run_brief` ... get it for every such idea" | Not in a data-use-2 run (`data_use.json` version 2): there step 9's common record replaces it; `run_brief --data-use 2` runs (every conductor run) never get it | `run_idea.py:369-378`; `run_idea/card.md:42-44` |
| 143-147 | "3 tests of its own logic" + "`--coins` (2026-11-25): 2 more tests" | 6 tests collected today | `pytest --collect-only unseen_test/helper/test_unseen_test.py` |

## orchestration/ideas_similarities_check/card.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 52 | "No threshold, no gate: ... (who else reads them is open: topic 41)" | Topic 41 is built: `select_next` reads `nearest_held`; the regime map is read by lines 7.e and 7.g and by `target_box` | `topics/41_...md:3`; `select_next.py:104-118`; `common/target_box.py:300-306` |
| 101 | `register/INDEX.md`: "one line per paying book: run, id, bar size, coins, engine (git sha), made on" | One line per paying **and** confirmed book, with a Kind column (470 books: 148 paying, 322 confirmed) | `ideas_similarities_check.py:188-199`; `register/books.json` |
| 134 | How to call: `RECORD --run NAME_run` and `--all` | Also `--no-compare` (add the book only) | `ideas_similarities_check.py:469` |
| 142-143 | "A window's bars are missing ...: refused with the message 'bars not found: rerun step 4 on the plan'; nothing is written" | When the bars are not local, the returns are read from the record's committed `chart_bars.csv.gz`; refused only when neither exists ("bars not found (nor a chart file): rerun step 4 on the plan", raised as `FileNotFoundError`). The card's own line 116-117 says the chart fallback | `ideas_similarities_check/helper/book_returns.py:37-50,64` |
| 153 | "(A journal line in `run_idea` comes with its call, if decided: topic 41.)" | `run_idea` writes the journal line `similarity_check` for every call | `run_idea.py:338-339` |

Missing from the card:
- Storage tree (92-108) omits `register/MATRIX.md` and `register/matrix.csv` (written by `write_matrix`, `ideas_similarities_check.py:431-461`; described under Output only).
- `--all` also fills each book's `side` from its record (`fill_sides`, `:228-239,481`), read by the regime map and `target_box`.

## orchestration/combine/card.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 1 | title "(designed 2026-11-25; not built)" | Built: `combine.py`, `update.py`, `final_test.py`, ...; versions v1 to v24 in `portfolios/` | `combine/helper/`; `combine/portfolios/` |
| 63 | step 10: `update.py`, "called by `run_idea` right after a candidate's common record" | Called at the end of `run_idea`, after step 7 and the unseen test | `run_idea.py:379-383` |
| 211 | "## How to call it (when built)" | Built (see line 1) | as above |
| 213-215 | `boxes.py` (no option); `update.py` "a version if the list changed" | `boxes.py` takes `--kind` (default paying) and `--out`; `update.py` builds when the list, the rules or a candidate's record sha256 change (the card's own line 63); `sizing.py` also takes `--write` | `boxes.py:133-134`; `update.py:7,16,258`; `sizing.py:111-114` |
| 230-231 | "status 2026-11-26: ... no common record exists yet, and no final test has been made" | Common records exist (`orchestration/common_record/*_run/`); one final test was made: `final_tests/final_XLM-SOL-DASH-UNI-LINK-FET-SHIB.json` and its folder (`report.md`, `analysis/`) | `ls combine/final_tests/` |

Missing from the card:
- `judge_unseen.py --version NAME` is not in "How to call it" (named at line 102 only) (`judge_unseen.py:51`).
- `test_boxes.py` and `test_sizing.py` exist beside `test_update.py`/`test_addition.py`; "Done when" names only the latter two.

## orchestration/common_record/card.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 80 | "every `paying` book of ... `books.json` (120 on 2026-11-26)" | 148 paying books today (a dated count) | `register/books.json` |

No other sentence found untrue: arguments (`--register`, `--shard`, `--only`, `--keys-file`), paths, 32 windows and 25 coins check out (`common_record.py:302-310`; `research_2016.json` 32 entries; `coins.py:30`).

## orchestration/forward_record/card.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 163 | "an hourly extension of the 6 coins is possible **until about 2026-12-17**" | That date is today; the card does not say whether it was done | dated statement |
| 169-170 | Open 5: "Holding here is the mean of the coins the portfolio has a return on that day; if next steps A10 fixes one holding bar, this definition follows it" | A10 was built 2026-11-27 (holding read from the coins' daily data files, `combine/card.md:82-88`); `forward_record` still takes holding from the strategies' chart files, so it did not follow | `forward_record/helper/forward_record.py:134-153` |

(README's "v4's record started, 0 days" is still true: `forward_record/v4/days.csv` has its header only.)

## orchestration/night_merge/card.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 21-22 | portfolio update: "a new version ... only when the list of candidates changed" | `update.py` builds when the list, the rules in force or a candidate's record change | `combine/helper/update.py:7,16,258` |
| 132-133 | Storage: "git's merge commits ... and the register's rebuild commit" | Also a third commit, "Portfolio version built after the night merges (combine/update.py), and its analysis" | `night_merge.py:617-621` |
| 170 | "Its tests pass (`helper/test_night_merge.py`, 15 with rule 8's, 2026-12-04)" | 21 tests (line 151 of the same card says 21) | `pytest --collect-only night_merge/helper/test_night_merge.py` |

## orchestration/portfolio_analysis/card.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 3-4 | "Status: built 2026-11-30 ...; **awaiting the designer's proof**" | Unverified: `runs/B24_BUILD_RUN.md:39-48` records proofs a to g with results; no file records a pending proof. The same phrase stands in `common/period.md`, `direction.md`, `regime.md`, `idea_category_record.md` | `runs/B24_BUILD_RUN.md:39-48` |
| 99 | "`helper/analyse_portfolio.py` (when built)" | Built; called by `update.py` after each version; analyses v6 to v24 exist | `combine/helper/update.py:313-315`; `ls portfolio_analysis/` |

## orchestration/regime_or_strategy/card.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 5 | "the standard was chosen by `../../runs/REGIME_OR_STRATEGY_PICTURE_RUN.md`" | No such file, and none in git history (`git log --all` empty); the picture's proof is `runs/regime_or_strategy_tool/proof_b.md` | `ls runs/`; `git log --all -- '*REGIME_OR_STRATEGY_PICTURE_RUN.md'` |

## orchestration/research_loop/card.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 1 | title "(designed 2026-12-02; not launched)" | Launched: four campaigns in `research_loop/` | `research_loop/*_campaign/journal.jsonl` |
| 145 | journal kinds "... pause, stop, report, resume" | The journal's kind is `reported` (`report` is a tick action, not a journal line) | `loop20261203b_campaign/journal.jsonl` (kinds: ..., `reported` 3); `conductor.py:595` |
| 231 | precondition 2: "Met once that branch is merged" | Met: every book's returns are in the clone (470 returns files for 470 books) | `register/returns/` (470), `register/books.json` (470) |
| 307 | "Status: built 2026-12-02, **not launched**" | Launched (see line 1) | as above |

## components/card.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 11 | "(Sections adapted from `../../HOW_WE_DESIGN_A_CARD.md` ...)" | From `components/` that path does not exist; the file is `../HOW_WE_DESIGN_A_CARD.md` (`steps_cards/HOW_WE_DESIGN_A_CARD.md`) | path check |
| 74 | index line: "`built: <class> (<settings>)` \| `exists: <class> (<settings>)`" | Lines are written `built: <Class> {json settings}` (no parentheses) | `components/INDEX.md:4-30` |
| 105 | "`--list`: prints the open wishes of those runs (run, plan id, wish name)" | It prints the open wishes **and the answered ones**; `--python` is optional | `components/helper/build_component.py:393-395` |

## components/INDEX.md

Each line is the record of an answer; three name a class that is no longer in `trading-bot/strategies/strategy_components.py`
(merged into another class afterwards, per the card's rule 1). True when written, not true of the code today:

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 10 | `night_012_run \| 012-04_... \| LowerWickShareComponent \| built: LowerWickShareComponent {}` | No class `LowerWickShareComponent` in the components file | `grep '^class ' trading-bot/strategies/strategy_components.py` |
| 11 | `... \| LowerWickComponent \| built: LowerWickPercentComponent {}` | No class `LowerWickPercentComponent` (card line 43-44: merged into `LowerWickComponent`) | as above; `components/card.md:43-44` |
| 15 | `night_013_run \| 013-01_... \| ConvexHighProximityComponent \| built: ConvexHighProximityComponent {...}` | No class `ConvexHighProximityComponent` (line 22 shows the same wish built as `HighProximityMomentumComponent`) | as above |

(340 record lines: 261 built, 71 exists, 8 cannot build; every other class named exists.)

## run_viewer/card.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 117-118 | `runs.html`: "committed on the run-visualizer branch ...; ignored elsewhere (.gitignore)" | `runs.html` (11 MB) is tracked on the current branch `night20261218-clean-up`, although `run_viewer/.gitignore` lists it; no `run-visualizer` branch exists locally | `git ls-files run_viewer`; `git branch -a` |
| 137 | "[x] The page lists the 11 runs" | `build_page.run_names` finds 127 run names today (a dated check) | `run_viewer/helper/build_page.py:126-136` |
| 158 | How to use: `python .../build_page.py` | The helper calls `pinned.ensure()` and takes no `--python`: it must be started with `VENV_PYTHON` (its docstring says so), or it refuses | `build_page.py:6,453-457`; `common/pinned.py` |

Missing from the card:
- Options `--cards DIR` and `--out FILE` (`build_page.py:442-443`).

## run_viewer/current_state.md

A measurement dated 2026-11-17; these sentences are not true today:

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 4 | "11 run names, measured" | 127 run names | `build_page.run_names` |
| 6-15 | the table of 11 runs | Covers 11 of 127 runs | as above |
| 22 | "(the six night runs share `NIGHT_RUN.md`)" | Eight runs map to `NIGHT_RUN.md` (night_005, 006, 012, 013, 014, 015, night_rsi, night_run) | `build_page.run_brief_file` over `run_names` |
| 34 | "`table.json` ... exists for 8 runs of 11" | 93 runs have `orchestration/run_idea/<run>/table.json` | `ls orchestration/run_idea/*/table.json` |
| 38 | "`bars.csv.gz` and `trades.json.gz` stay local ..., and none exist on this machine" | Some exist on this machine (local files found under `04_backtest/`) | `find 04_backtest -name bars.csv.gz` |
| 41 | "**holding the coins** cannot be drawn at all: no committed file holds the coins' return per window" | The committed chart files hold each coin's close; the backtest page draws "the strategy against holding the coin" per coin (holding all coins on the window chart is still not drawn) | `run_viewer/card.md:94-98`; `04_backtest/helper/chart_files.py` |
| 74-75 | "this page shows no date" | The page shows the record's own dates (journal lines, engine run times) | `run_viewer/card.md:34-35,81-83`; `build_page.py:380-388` |

---

## Found, not documentation (faults in rules or code noticed; not fixed)

1. **The judge never runs in a conductor run.** The research loop's session prompt starts `run_brief` without `--need`
   (`research_loop/helper/conductor.py:261-262`), and the judge runs only in a run with a need (`in_run.run_need`).
   No run on the working branch has a `need.json` yet (`v8coins_direction_run`, on its own branch, has one: started by hand). The operator's words (`in_run.py:1-2`: "launch the judge on every run of the research
   workflow") are met only for runs started by hand with `--need`.
2. **`run_brief`'s own text says 8 research coins**, the code draws 12: docstring of `start_data_use` and the `--data-use`
   help (`run_brief.py:140,169-170`) against `common/coins.py:26` (`RESEARCH_SIZE = 12`). Its usage docstring
   (`run_brief.py:3-5`) also omits `--need`.
3. **`loop.jsonl`'s "why" does not show what decided the pick**: it logs score, record, line and generation
   (`loop.py:318`), while the rank is by group, then priority = score x w (and group 1.5). The audit trail cannot show
   why an idea of lower score went first.
4. **Two definitions of holding.** `forward_record` takes holding from the strategies' chart closes
   (`forward_record.py:134-153`), the method `combine` dropped in A10 for the coins' daily files (`combine/card.md:82-88`).
5. **`held.json` is frozen** at topic 44's 20-book portfolio of 2026-11-24 (`register/held.json`: `source`
   `topics/44_review/p1_candidates_earning.csv`); the portfolio is now v24. `select_next`'s w ("the portfolio's books")
   reads that old portfolio.
6. **A 11 MB generated page is committed** on the working branch (`run_viewer/runs.html`) against its `.gitignore` and the
   rule "Records stay small" (CLAUDE.md).
7. **Broken relative path** in `components/card.md:11` (`../../HOW_WE_DESIGN_A_CARD.md`).
8. The pinned-environment sentence copied into every card ("started with another Python and `--python VENV_PYTHON`, it
   starts again ...") does not apply to helpers with no `--python` (`select_next`, `ideas_similarities_check`,
   `combine`'s helpers but `final_test`, `run_viewer`): `pinned.ensure` would pass `--python` through and argparse refuse it.

# Night of 2026-12-18, session F: the clean-up (documentation as-is, structure, names)

## State (updated at each stage)
2026-12-18 00:24 UTC. Branch `night20261218-clean-up` (from `ccr-6624e33e-aakrpv` at `1ba472b8d50`; the working
branch merged in once, `46f20845dbc`, the designer's fix of f1 and f2). **Stages 1, 2 and 3 done and pushed** (commits
in "Stage 3"); the cards' tests after them: 531 passed, the same 5 known failures, 2 skipped; an independent check of
the documentation found 14 errors, all corrected (`90c4e3bca3d`, `502912c9e49`). Nothing running. 05:50: the final
message sent to "@parent" (asked early by the orchestrator: the usage window may end near 08:40). Session ended.

## The need
**Make the live trading (the portfolio and its coins) stronger: a higher yearly return at the accepted worst fall, on
years not used to choose.**

This session's own need: the repository says only what is true today, each thing is in one place named after what it
is, and every step and function follows the same layout. The operator (verbatim): "one last idea of session : cleaning
restructuring, standardization of the code. Knowing we made several improvments this week, might be good to step back
on what was documented and ensure it only reflect the as-is features. Plus checking and moving folder and code in a
structured way. Ensuring the naming/convention/cards are clean."

How it serves the night's need: a repository that says only what is true lets the next sessions build on the right
rule the first time (no session reads a replaced step's card and follows it).

## Purpose and expected outcomes (before starting)
| Outcome | Reading |
|---|---|
| (a) the picture measured, the list written, the safe parts done on this branch in separate commits, the tests as before | the list and the branch go to the operator for approval |
| (b) the picture and the list, but the moves too risky with five branches open | the list waits for the merges |
| (c) a fault found in a rule | listed under "found, not touched" |

Limits: no move or rename under `trading-bot/`, `orchestration/{combine,select_next,loop,run_idea,run_brief}`,
`components/`, `common/data_available.md`, `01_brief`, `02_ideation`, `03_test_plan` or the steps' prompts tonight
(other sessions change them); no run record or result deleted; nothing in `archive/`; no change of behaviour.

## Stage 1. The picture (measured 2026-12-17, 23:36 to 23:52 UTC)
How it was measured: every tracked `.py` of `steps_cards/` outside the runs' folders (477 files) parsed for its imports,
its `sys.path` folders and the helper paths it names (who calls whom); every folder's layout listed; every card of
`reasoning/`, `orchestration/`, `components/`, `run_viewer/`, the steps, `common/`, `topics/`, `runs/INDEX.md`, the
READMEs and `CLAUDE.md` read against the code (four read-only reviewers, their tables in
`night_20261218_clean_up/picture_*.md`, each claim with its file and line; the claims used below were checked again by
hand, one was wrong and is marked there). The tests' counts by `pytest --collect-only` on the pinned venv.

### 1.1 The repository in numbers
| Folder | Tracked files | What it is |
|---|---|---|
| `04_backtest/` | 1,672,550 | step 4's records: per coin and fold `metrics.json`, `manifest.json`, `forecast_distribution.csv` (488,303 each), `engine_log.txt` (98,325): 96 % of the repository's 1,747,497 files; `git status` takes 7 s |
| other steps 01 to 07g | 55,869 | the steps' cards, helpers and runs' outputs (97 to 121 named runs per step) |
| `orchestration/` | 2,907 | 13 functions |
| `reasoning/` | 1,875 | 21 folders and a README (below) |
| `runs/` | 1,527 | 145 records, 70 working folders, `INDEX.md` |
| `topics/` | 1,321 | 75 topic cards, 13 `NN_review/` folders (`57_review/`: 1,081 files of 22 run records) |
| `components/`, `common/`, `run_viewer/` | 186, 58, 7 | |

### 1.2 The reasoning layer: three designs side by side, one current
| Design | Folders | Called today by | Its card says it is replaced |
|---|---|---|---|
| **today's, 2026-12-14 to 16: facts → why → need → direction → (research run) → check** | `facts/`, `why/`, `need/`, `direction/`, `check/` | `check/helper/in_run.py` by `run_brief`, `run_idea`, `select_next`, `07_common/helper/analyse.py` (line 7.d); `check.py` by `run_idea`; the others are started by hand | (current) |
| the operator's tools of 2026-12-10, kept | `comparison/` (its functions read by why, check, facts), `judge/` (the change judge; called by `replay/`), `replay/`, `information/` (the catalogue) | yes, as tools | no |
| 2026-12-13: diagnosis → hypotheses → room (the need) → rank, chained by `directions/` | `diagnosis/`, `hypotheses/`, `room/`, `rank/`, `directions/` | **nothing current** (only each other), except `room.observations`, imported by today's `facts.py` | room: by `need/card.md` only; diagnosis: by `facts/card.md` only ("will replace"); hypotheses, rank, directions: nowhere (the replacement is topic 72's decision of 2026-12-15, "the layer's order: fact, why, need, how") |
| 2026-12-10: the cycle | `cycle/`, `plan_test/`, `read_test/`, `challenge/` | **nothing current** (only each other) | by `README.md` only ("belong to the earlier design ... until the operator's clean-up list") |
| 2026-12-16 night | `how/`, `theme/`, `box/` | **nothing current** | yes: "Replaced 2026-12-16 by `../direction/` ... kept until the clean-up list" |
Hidden ties found: (1) `facts.py` imports `room/helper/room.py`'s `observations` (the sizing frame, one row per coin-day
and book); (2) the need's only tests (5) are in `how/helper/test_need_how_box_theme.py`; (3) `why/helper/decisions.py`
puts `room/helper` on its path but imports nothing from it; (4) `common/lib.py`'s `frame_aspects`, `in_frame`,
`OUT_OF_FRAME`, `LAYER_TEST_KINDS` and `common/portfolio_gap.py`, `hypothesis.md`, `reasoning_cycle.md`,
`portfolio_gap.md` are read only by the earlier designs. The tests in the earlier designs' folders: 125 (plus 2 of
`common/test_portfolio_gap.py`).
"The judge" names two things: `judge/` (the change judge, 2026-12-10, the operator's tool) and `check/` (whose card
is titled "the judge", the last step of today's chain); session A builds tonight a third, "the honest judge" of a
portfolio rule.

### 1.3 Cards against the code (sentences no longer true; "missing": what the code does that the card does not say)
| Area | Untrue | Missing | The heaviest |
|---|---|---|---|
| `reasoning/README.md` | 21 | (today's 5 steps unnamed) | describes the 2026-12-10 and 12-13 designs as current; never names facts, why, need, direction, check |
| reasoning cards (facts, why, need, direction, check, comparison, judge, replay, information) | 32 | | "the step after is the need (`../room/`)", "... the how"; facts "read by the why" (it is read by nothing); replay "the four parts in build" (built); judge "used by the cycle" (no step calls it since R4) |
| earlier-design cards (9 of 12) | do not say they are replaced | | room, diagnosis, hypotheses, rank, directions, cycle, plan_test, read_test, challenge |
| `orchestration/` README and 13 cards | 52 | 20 | README: `combine`, `common_record` have no row, research_loop "not launched" (4 campaigns ran), select_next "one score" (ranked by group then score x w); run_brief/run_idea/select_next/loop do not describe the judge in a run (`--need`, the Judge column, `judge/` files, group 1.5); combine titled "not built" (v1 to v24 built) |
| `components/` card and INDEX, `run_viewer/` card and state | 16 | 1 | a broken link to HOW_WE_DESIGN; `runs.html` (11 MB) committed against its `.gitignore`; `current_state.md` measured on 11 runs (127 today) |
| steps 01 to 07g and `common/` | see 1.5 | | |
| `CLAUDE.md` | 15 | the reasoning layer, 7 orchestration functions, `run_viewer`, `runs/`, `deploy/trading_bot/` | "Nothing here trades live" (v8 trades live, NEXT_STEPS:30, 36); `ideas_similarities_check` "called by hand" (run_idea calls it, `run_idea.py:337`); `research/TRIALS.csv` names no file |
| `strategy_designer_v2/README.md`, `HOW_WE_DESIGN_A_CARD.md` | 2, 2 | | the README names only steps, common, orchestration |
| `topics/` (README, NEXT_STEPS) | 32 | 23 topic cards in neither table | "Now, in order (2026-12-09)" 8 days old; T72 "being built"; 14 cards marked open whose subject exists |
| `runs/INDEX.md` | 2 | 32 records not listed (nothing after 2026-12-04) | one record listed twice |
| `live_preparation/` README and plan | 4 | 5 cards and folders not listed | "Nothing here trades" against "first live order 2026-12-09" |

### 1.4 Layout and conventions (counted)
| Convention | Count | Exceptions |
|---|---|---|
| a folder = `card.md` + `helper/` (+ `validation/`) + `<name>_run/` | 49 folders (13 steps, components, run_viewer, 13 orchestration, 21 reasoning) | outputs kept under other names: `combine/{portfolios,final_tests,additions}`, `forward_record/v4`, `portfolio_analysis/v6..v24`, `research_loop/*_campaign`, `ideas_similarities_check/register`, `rank/gains`, `information/catalogue.*` (outputs of a function that is not per run: the same rule should name them; today they differ) |
| `validation/` once a card is validated | 34 of 49 | none in why, need, direction, check, how, theme, box, combine, common_record, forward_record, night_merge, portfolio_analysis, regime_or_strategy, research_loop, run_viewer |
| exercise folders removed after validation | | `exercise_run/` kept in plan_test, read_test, challenge, diagnosis (earlier designs) |
| tests in `helper/test_<module>.py` | every folder with code but need (its tests in how's file), box, theme | `05_verification/planted_test/`, `replay/helper/test_part_*.py` |
| a helper: docstring, `def main()`, `if __name__ == "__main__"`, `pinned.ensure()` first | 55 of 60 | `forecast_scale.py`, `common/idea_category.py`, `common/target_box.py`, `common/pinned.py` (main block, no `main()`); `unseen_test.py` (two `def main`) |
| helper named after the step's action | | `make_brief`, `make_ideas`, `make_test_plan`, `run_backtest`, `make_verdict`, `check_profitability`, `analyse`, `<function>.py` in orchestration (but `conductor.py` in research_loop, `analyse_portfolio.py` in portfolio_analysis), reasoning: `<step>.py` (but `compare.py` in comparison, `catalogue.py` in information, `diagnose.py`, `hypothesize.py`) |
| run records `runs/<NAME>_RUN.md` | 108 of 143 | `BUILD_<X>.md` 12, `<X>_BUILD_RUN.md` 16, 6 without `_RUN`, 1 lower case (`night20261210_phase_d.md`); night records by number, by date and by subject |
| a record's working folder = its name in lower case | 52 of 70 | 7 `build_x`, 5 drop `build`, 1 adds `_night`, 5 with no record of their name; 22 records' folders are in `topics/57_review/`, one in `topics/08_review/` |
| topic cards `NN_kebab-title.md` | 75 of 75 | `08_review/` holds topic 44's files |
| the three words of the status of a step | | "built", "approved", "provisional", "for the operator's review": no common list (NEXT_STEPS has one for its own table) |

### 1.5 Steps and `common/` (`night_20261218_clean_up/picture_steps_common.md`)
| Area | Untrue | The heaviest |
|---|---|---|
| step cards 01 to 07g, `HOW_WE_DESIGN_A_CARD.md` | 35 | the link `../../HOW_WE_DESIGN_A_CARD.md` broken in 8 cards (04, 07_common, 07a to 07g); "the note after the brief is the box" in 01, 02, 07_common (it is the run's whole direction: box, lacking kinds, kinds, and the judge's note for 7.d); step 4 "only the viewer reads the chart files" (the judge, the similarity check, the common record, unseen_test and combine read them); "6 measures" of step 6 (5); brief 004's example names a file that does not exist; `exercise_k/` (the reasoning steps used `exercise_run/`) |
| `common/README.md` | 7 | 6 files not in its index; "no step reads `idea_category.md`" (target_box reads it); `portfolio_book.py` "read by comparison and judge" (also facts, why, check) |
| other `common/*.md` | 11 | "19 coins" in `data_available.md`, `unseen_dates.md`, `unseen_coins.md` (48 have daily data); `hypothesis.md` and `reasoning_cycle.md` "built: not yet" (built 2026-12-13, replaced since); `direction.md`'s "A research direction" describes the cycle's output, not `reasoning/direction/`; `data_use.md` "part 7, the watched pilot, not run" (it ran), Open 1 "8 research coins (proposed)" (12, decided) |
| `common/*.md` used only by the earlier designs | 4 | `hypothesis.md`, `reasoning_cycle.md`, `portfolio_gap.md`, `trading_principles.md` (no current step or tool reads them); `change.md`, `replay.md`, `information.md`, `comparison.md` serve the operator's tools (kept) |

## Stage 2. The list (the proposal)
"Tonight" = done on this branch, one commit per kind (approve or drop each apart). "After the merges" = waits until the
night's branches (A, B, C, E and the runs) are merged, because it touches a folder they change; doing it now would make
their merges conflict. Every row changes words, names or places, never what a rule does.

### (a) Documentation to correct so that it describes the as-is only
| # | What | The correction | Reason | Risk, what it breaks | When |
|---|---|---|---|---|---|
| a1 | `reasoning/README.md` | rewritten: today's chain (facts → why → need → direction → research run with `--need` → check), each step's command and files, the tools kept (comparison, judge = the change judge, replay, information), the earlier designs named as such with the date and the decision that replaced them | 21 untrue sentences; the README is what a session reads first | none (words) | tonight |
| a2 | cards of `facts`, `why`, `need`, `direction`, `check`, `comparison`, `judge`, `replay`, `information` | the 32 sentences of 1.3 (step before/after, outputs, test counts, "in build", who uses it); `judge/` called "the change judge" wherever "the judge" could mean `check/` | they send a reader to `room/` and to "the how" | none | tonight |
| a3 | `orchestration/README.md` | rows for `combine` and `common_record`; research_loop launched; select_next's rank (group, then score x w); the judge in a run | 5 untrue, 3 missing | a one-line conflict if A adds a row (trivial) | tonight |
| a4 | cards of `unseen_test`, `ideas_similarities_check`, `common_record`, `forward_record`, `night_merge`, `portfolio_analysis`, `regime_or_strategy`, `research_loop`, `run_viewer` (+ its `current_state.md` marked as the 2026-11-17 measure) | their 22 rows of 1.3 | dated statuses ("not launched", "when built") | none | tonight |
| a5 | cards of `run_brief`, `run_idea`, `select_next`, `loop`, `combine`, `components` (+ `components/card.md`'s broken link) | their 30 rows + 14 missing (the judge in a run, `--need`, group 1.5, `--target-box` directions, combine built) | the most-read cards of the workflow | **E and A change these folders tonight** | after the merges |
| a6 | `topics/NEXT_STEPS.md`, `topics/README.md` | the 23 topic cards in neither table added; statuses brought to the cards' own (T31, T34, T41, T67, T70, T71, T72); MEASURED, MERGED, OPEN defined; the "Now, in order" of 2026-12-09 marked with its date; E28 (DONE) removed | the one list | none | tonight |
| a7 | topic cards marked open whose subject exists (07, 10, 11, 12, 44, 58, 60, 61, 65, 72) | each status line says what exists, with its file (the decision stays the operator's: "open" kept where something is left) | 14 cards say "open" or "not launched" of built things | none | tonight |
| a8 | `runs/INDEX.md` | the 32 missing records added; the duplicate line merged; the kind `build` folded into `build record` | "A new file adds its line here" | none | tonight |
| a9 | `CLAUDE.md` (**the operator's file: proposed, its own commit**) | the workflow paragraph names the reasoning layer and the orchestration functions; `ideas_similarities_check` called by `run_idea`; `deploy/trading_bot/`, `run_viewer/`, `runs/`, `topics/` in the table; "Nothing here trades live" replaced by what is true (the bot trades v8 live from the host; the research here does not trade); `research/TRIALS.csv` → "any ledger" | 15 untrue sentences | the operator decides each sentence | tonight, as a proposal |
| a10 | `strategy_designer_v2/README.md`, `HOW_WE_DESIGN_A_CARD.md` | the README names all `steps_cards/` folders; HOW_WE_DESIGN: the run brief may be the night's record, "Push to" line | | none | tonight |
| a11 | cards of 04, 05, 06, 07_common, 07a to 07g, `common/README.md` and `common/*.md` (but `data_available.md`) | the rows of 1.5: the broken link, "the note is the box", the chart files' readers, "6 measures", "19 coins", the statuses, `direction.md`'s research-direction section rewritten to today's `reasoning/direction/`, the README's index | 46 untrue sentences | a one-line conflict if A edits `common/README.md` (it adds a card tonight) | tonight |
| a11b | cards of 01, 02, 03, `common/data_available.md` (19 coins → 48; its fold lists) | their rows of 1.5 | | **other sessions change these folders tonight** (C on data) | after the merges |
| a12 | `live_preparation/README.md`, `00_plan.md`, `06_live.md` | statuses (03 merged, 05 done), the unlisted cards and folders, "Nothing here trades" | contradicts NEXT_STEPS | **B works in live_preparation tonight** | after the merges |

### (b) What is obsolete and to remove (git keeps it; the runs' records are kept in place)
| # | What | Reason | Risk, what it breaks | When |
|---|---|---|---|---|
| b1 | the code (`helper/`) of the 12 earlier-design folders: `cycle`, `plan_test`, `read_test`, `challenge` (2026-12-10); `diagnosis`, `hypotheses`, `room`, `rank`, `directions` (2026-12-13); `how`, `theme`, `box` (2026-12-16 night); each card replaced by a three-line card: replaced on <date> by <step>, the decision, the last commit holding the code; the folders keep their runs' records (`*_run/`, `validation/`, `exercise_run/`), unchanged | nothing current calls them (1.2); their cards say "kept until the clean-up list"; obsolete beside current misleads (a reader of `room/card.md` finds "the need") | 125 tests go with them (the count after is checked: 652 − 120 + 0 = 532 passed, the 5 need tests kept, see b0); the records' scripts in `replay/validation/` that import `diagnosis/helper/facts.py` (records of a proof, not run by anything) would no longer run | tonight |
| b0 | first, the two ties: the need's 5 tests moved from `how/` to `need/helper/test_need.py` (verbatim); `room.observations` moved verbatim into `facts/helper/facts.py` (and the dead `room/helper` path dropped from `why/helper/decisions.py`) | without it b1 breaks facts and loses the need's tests | the move of a function: proven by facts' tests and a rerun of facts on v8 compared file by file with `facts/v8_run/` | tonight (with b1) |
| b2 | `common/portfolio_gap.py`, `test_portfolio_gap.py`, `portfolio_gap.md`, `hypothesis.md`, `reasoning_cycle.md`, `trading_principles.md`; `common/lib.py`'s `frame_aspects`, `in_frame`, `OUT_OF_FRAME`, `LAYER_TEST_KINDS` | read only by the code removed in b1 | 2 tests; a one-hunk change of `lib.py` (other sessions may edit other lines of it: git merges distinct hunks) | tonight |
| b3 | `run_viewer/runs.html` (11 MB generated page) untracked | its own `.gitignore` lists it; "records stay small" | the page is rebuilt by `build_page.py`; whoever opens it from git loses it | tonight |
| b4 | `check/v8_run/` old content | it is a record (the night's provisional check): **kept**, its card says so | | not removed |

### (c) What to move or rename, to which place, by which standard
| # | What | To | Standard | Risk, what it breaks | When |
|---|---|---|---|---|---|
| c1 | `room.observations` → `facts/helper/facts.py`; need's tests → `need/helper/test_need.py` | (b0) | one place per thing; tests beside their code | proven by rerun | tonight |
| c2 | `reasoning/check/` → `reasoning/judge/`, and `reasoning/judge/` → `reasoning/change_judge/` (or: keep `check/` and call it "the check" everywhere) | one word, one thing | named after what it is | `check/` is imported by `run_brief`, `run_idea`, `select_next`, `07_common` (E); `judge/` by replay and E's fix of `test_judge.py`; and A builds "the honest judge" tonight | after the merges; **the operator chooses the words** (three judges) |
| c3 | `orchestration/research_loop/helper/conductor.py` → `research_loop.py`; `portfolio_analysis/helper/analyse_portfolio.py` → `portfolio_analysis.py`; `comparison/helper/compare.py`, `information/helper/catalogue.py` | the folder's name | one convention for orchestration and reasoning: `helper/<folder>.py` (the steps keep their verbs) | every caller and card that names them | after the merges |
| c4 | the 12 `BUILD_<X>.md` → `<X>_BUILD_RUN.md`; the 6 records without `_RUN`; `night20261210_phase_d.md` | `<NAME>_RUN.md` | `HOW_WE_DESIGN_A_CARD.md`'s `<NAME>_RUN.md` | their citations in cards and topics (to rewrite); records' own text unchanged | after the merges (citations in folders A/E touch) |
| c5 | `topics/57_review/{a2,b15..b21,regime,regime_retest,short_ideas,weak_years}` (22 records' working files), `topics/08_review/` (COMBINE_TEST_RUN's files, topic 44) | `runs/<record>/`; `topics/44_review/combine_test/` | a record's files beside its record; a topic's beside its topic | 22 records cite the old paths (records' text unchanged; a line in INDEX says where they went) | after the operator's go (moves of 1,100 files) |
| c6 | outputs not per run (`portfolio_analysis/v*`, `forward_record/v4`, `research_loop/*_campaign`, `combine/portfolios`) | keep, and write the rule in HOW_WE_DESIGN: "a function's outputs per version are in `<folder>/<version>/`; per campaign in `<campaign>_campaign/`" | one rule written, not a move | none | tonight (the rule's words) |

### (d) Conventions that differ, and the one to keep
| Convention | Variants found | Keep | Why |
|---|---|---|---|
| helper's name | verb (`make_brief`), folder name (`run_idea.py`), other (`conductor.py`, `analyse_portfolio.py`, `compare.py`, `catalogue.py`, `diagnose.py`) | steps: the verb (as today); functions and reasoning steps: `<folder>.py` | the command names the folder twice, nothing to remember |
| the main block | `pinned.ensure()` first: 55 of 60; `def main()` 35, `def main(argv=None)` 7 | `def main()`, `pinned.ensure()` first | the most common form; the pinned rule |
| tests | `helper/test_<module>.py` (most); need's in how's file; `test_part_*.py` | `helper/test_<module>.py` | the module's tests beside it |
| validation | `validation/reading.md` once validated; none in 15 folders | `validation/` for every validated card | HOW_WE_DESIGN |
| run records | 5 name patterns | `runs/<NAME>_RUN.md`, its folder `runs/<name>/` (lower case, same words) | HOW_WE_DESIGN |
| status words | built / approved / provisional / for review / kept until / replaced | one list in HOW_WE_DESIGN: designed, built, proven, approved (by whom, when), replaced (by what, when) | a card's first line says what is true |

### (e) What I would NOT touch, and why
| What | Why |
|---|---|
| `04_backtest/`'s 1.67 M per-fold files | the steps 5 to 7 and the viewer read them; making records smaller is a design change (what is a summary), not a clean-up: a topic card for the operator (`topics/76_...`) |
| `trading-bot/`, `deploy/`, `live_preparation/`, `strategy-research/` | shared or live code; B works there tonight |
| the two recorder copies (`strategy-research/tools/recorder/`, `deploy/kraken_recorder/recorder/`) | they differ; which is live is the operator's (found, below) |
| `archive/` | read only |
| every run record and result, `check/v8_run/` | records are kept |
| the steps' prompts, `01_brief`, `02_ideation`, `03_test_plan`, `common/data_available.md`, `combine`, `select_next`, `loop`, `run_idea`, `run_brief`, `components` | other sessions change them tonight |

### Found, not touched (faults in rules or code; for the operator or the session that owns them)
| # | What | Evidence |
|---|---|---|
| f1 | a run is judged only when started with `run_brief --need C`; the direction's command and the research loop's conductor did not pass it (sent to "@parent" at 23:49). **The direction's command fixed by the designer, `46f20845dbc` (merged here).** The conductor: not a fault (the designer): its runs target a box by the older direction; the open wiring of the reasoning layer into the loop | `conductor.py:261-262`; `in_run.run_need` |
| f2 | the judge's outside falls fell back silently to v8 when `need.json`'s portfolio path did not resolve. **Fixed by the designer, `46f20845dbc`** (the path resolved from the cards' folder or the root, else refused) | `check.py` `portfolio_file` |
| f3 | the direction's per-part requirements (signals, holding periods) are checked by nothing: the judge reads `need.json` and `chain.json`, never `direction.json` | `check.py:109-165` |
| f4 | `run_brief`'s docstring and `--data-use` help say 8 research coins; the code draws 12 | `run_brief.py:140,169`; `coins.py:26` |
| f5 | `loop.jsonl` logs score, record, line and generation, not the group and the w that decided the pick | `loop.py:318` |
| f6 | two definitions of holding: `forward_record` from the strategies' chart closes, `combine` (A10) from the coins' daily files | `forward_record.py:134-153` |
| f7 | `register/held.json` frozen at topic 44's 20-book portfolio (2026-11-24); select_next's w reads it, the portfolio is v24 | `register/held.json` |
| f8 | the pinned sentence copied into cards ("with `--python VENV_PYTHON` it starts again") is false for helpers with no `--python` (select_next, ideas_similarities_check, combine's, run_viewer) | `pinned.py`, their argparse |
| f9 | two diverging copies of the Kraken recorder; only one's tests run | `run_tests.py:94` |
| f10 | `forward_record/v4`: 0 days recorded since 2026-11-27; no later version has one | `forward_record/v4/days.csv` |
| f11 | `replay/validation/*.md` name `test_admission.py` (it is `test_part_admission.py`) | |
| f13 | `07_common/helper/analyse.py:209` takes the coins a `same-idea-on:` block may name from the text of `data_available.md`, which names 19 coins: lines 7.a and 7.b cannot propose the 29 other coins with data | `analyse.py:209` |
| f14 | `07d_not_profitable/helper/line.yaml`: "at most 2 of step 6's 6 measures" (5) | |
| f15 | `common/engine_changes.md` has no line after 2026-11-20; topic 62 (2026-12-04) changed the warm-up the wrapper loads; not verified whether results changed | `data_use.md:55,101` |
| f16 | is the bot trading live? `topics/NEXT_STEPS.md` says "v8, now live" and "first live order 2026-12-09", the night's need speaks of "the live trading", but `live_preparation/06_live.md` (status 2026-12-08) says "Nothing built", no real order sent; the repository shows no real order: the host runs paper and its service never passes `--orders on` (`deploy/trading_bot/trading-bot.service`); CLAUDE.md's proposal (a9, fixed) says so: the operator to confirm | the files named |
| f17 | `topics/NEXT_STEPS.md`: T67's "measured, allocation steps: no gain" has no record on this branch; T65 (the 24 coins' history against the 962-day warm-up) not recorded | NEXT_STEPS |
| f12 | every `campaign.json` names `/home/user/venv/bin/python`, absent in a fresh container | `research_loop/*_campaign/campaign.json` |

## Stage 3. Done on this branch (one commit per kind; each can be approved or dropped apart)
| Commit | Row | What | Proof |
|---|---|---|---|
| `f3bbc7356b5` | c1 (b0) | the need's 5 tests moved to `need/helper/test_need.py`; `observations` moved from `room/` into `facts/helper/facts.py`; `room/helper` off the paths of facts and why | facts rerun on v8 before and after: `days.csv`, `facts.json`, `facts.md` byte-identical; the 6 folders' tests 50 passed. (Committed before (a), because the corrected cards describe it.) |
| `895e6ae766e` | a1-a4, a6-a8, a10, a11 | 72 files of words: reasoning README rewritten and 18 cards; orchestration README and 9 cards; steps 04-07g; common README and 7 cards; NEXT_STEPS (75 topics listed), 19 topic status lines; runs/INDEX (143 records) | no `.py` changed; the tests below |
| `5a64c448e54` | b1 | the 12 earlier-design folders' code and cards (104 files, 9,978 lines) removed; a short card in each; their records kept | the tests below (120 removed with the code) |
| `8146d1f195c` | b2 | `common/portfolio_gap.py` (+2 tests), `reasoning_cycle.md`, lib's frame functions removed; `hypothesis.md`, `portfolio_gap.md`, `trading_principles.md` kept (still cited, or the operator's principles), with a status line | the tests below |
| `76e30be362c` | b3 | `run_viewer/runs.html` untracked (the card's rule of 2026-11-17: committed on the run-visualizer branch, ignored elsewhere) | the file stays on disk |
| `cde30f4e5f9` | a9 | **proposal**: CLAUDE.md and HOW_WE_DESIGN_A_CARD.md (see the commit message) | the bot's tests measured for it: from its folder 1,841 passed, 0 failed, 16 skipped; from the root 1,835 passed, 6 failed (3 `test_cul273b_reindex_wiring`, 1 `test_engine_warmth`, 2 `test_built_components`), 16 skipped |
| `9e6f7ee914c` | e1 | topic 76 (the backtest's per-window files: 96 % of the repository) | |
**The cards' tests after all the commits** (00:19, `-n 2`, 9 min 50 s): **531 passed, 5 failed, 2 skipped**. Expected:
652 before + 1 (the designer's new test in `check`, merged) − 120 (b1) − 2 (b2) = 531. The 5 failures are the same 5
known reference tests; nothing new fails.
**An independent check of the documentation commits** (00:30, a reviewer that did not write them; its table:
`night_20261218_clean_up/review_of_the_documentation.md`): 14 errors in the added lines, all corrected in two commits
(a9 fix `90c4e3bca3d`, a fix, below). The two that changed the operator's meaning, both in the CLAUDE.md proposal:
"the bot trades the live portfolio" (false: no real order sent, the host runs paper, its service never passes
`--orders on`) and the ledger rule narrowed to "trial ledger" (back to "any ledger"). Others: facts has a
`validation/`; the judge reads none of the direction's requirements; two more readers of the chart files; 32 runs in
runs.html, not 33; 3 campaigns launched runs, not 4; replay reads portfolio_book; a link to a removed file; a planned
use dropped without a record (restored as a quote).
Not done tonight (after the merges or the operator's): a5, a11b, a12, c2-c5; (d) is a proposal.
The commands of CLAUDE.md after the commits: `run_idea --help`, `loop --help` (with `--python`), `select_next --help`
(with the venv), and the reasoning helpers' `--help`: all work.

## Journal (UTC)
- 23:40 started; read CLAUDE.md, HOW_WE_DESIGN_A_CARD.md, the night's plan, the brief. A pinned venv built in the
  session's scratch folder (`trading-bot/requirements.txt`, pandas 2.3.3).
- 23:49 note to "@parent": runs are judged only with `--need`, which the direction's command and the conductor never pass (f1), and f2.
- 23:53 stage 2 written: (a) 13 rows, (b) 5, (c) 6, (d) 6 conventions, (e) 6, found 15; reported to "@parent".
- 00:05 a container restart stopped a test run and the a9 commit; both redone.
- 05:50 the final message to "@parent" (the orchestrator asked for it now, not at 09:00).
- 00:19 the cards' tests after (b): 531 passed, the same 5 failed, 2 skipped (as expected).
- 23:46 **the cards' tests before any change** (`pytest -q strategy_designer_v2/steps_cards -n 4`, 8 min 21 s):
  **652 passed, 5 failed, 2 skipped**. The 5 failures are the known v8 reference numbers
  (`common/test_portfolio_book.py` x2, `reasoning/judge/helper/test_judge.py` x1, `reasoning/replay/helper/test_part_sizing.py` x2;
  `NIGHT_20261217_RUN.md`, "the records and the reference no longer agree"); the 2 skipped are the night-merge tests
  that need commits absent from a clone (the "7 known" of the brief: 5 failures + 2 skipped here).

# Audit: root documentation, topics index, runs index (2026-12-17, branch `night20261218-clean-up`, read only)

Method: `ls`, `git ls-files`, `grep`, reading the files; no test, backtest or model call was run. The clone is shallow
(51 commits), so commit ids that documents cite (`c534774`, `0594a78`, `003880a898b`, `ba14d934645`, `01a4dcfe720`) cannot be
checked here. There is no pinned venv in this container (`/home/user/venv`, named in every `campaign.json`, is absent), so no test
count could be measured.

Every row below is a sentence or index entry that is no longer true (or never covered what exists today). Line numbers are those
of the file named in the first column.

---

## Part 1. `CLAUDE.md`, `strategy_designer_v2/README.md`, the `steps_cards/` root

### 1a. `CLAUDE.md`
| file:line | the sentence or entry | what is true today | evidence |
|---|---|---|---|
| CLAUDE.md:5 | "Nothing here trades live." | The repository holds the live bot and its host deployment. Whether real orders have been sent is contradicted between documents: NEXT_STEPS says yes (2026-12-09), the stage 6 card says no | `trading-bot/live/` (card.md:48 `--mode live --orders on`), `deploy/trading_bot/` (systemd `trading-bot.service`, `install.sh`); `topics/NEXT_STEPS.md:36` "first live order 2026-12-09"; `NEXT_STEPS.md:30` "v8, now live"; but `live_preparation/06_live.md:5` "Nothing built", and its "Today (2026-12-08)" table says "no real order ever sent" |
| CLAUDE.md:11 | strategy-research: "Still live inside it: the Kraken recorder (`tools/recorder/`) and the holdout-date check (`tools/holdout_date_gate.sh`)" | Other files in it are still read by today's code and CI: `config/campaign_config.yaml` (read by step 4's folds), `workflow_artifacts/schemas/` (read by `run_protocol.py`, step 4's engine wrapper), `config/holdout_gate_exemptions.txt` (read by the gate), `config/requirements-mac.txt` (installed by CI). The recorder is also shipped to the live host | `trading-bot/backtest/research_folds.py:367`; `trading-bot/backtest/workflow_artifact_validation.py:34`, imported at `run_protocol.py:36`; `.github/workflows/tests.yml:44-47,60`; `deploy/trading_bot/install.sh:52-56` |
| CLAUDE.md:11 | "its last runnable state is commit `c534774`" | Cannot be checked here (shallow clone) | `git cat-file -t c534774` gives "Not a valid object name" |
| CLAUDE.md:13 | "Also at the root: `deploy/kraken_recorder/` ..." | `deploy/` also holds `deploy/trading_bot/` (the live bot's host files: `RUNBOOK.md`, `install.sh`, `healthcheck.sh`, `status.py`, 3 systemd units), which is not named anywhere in CLAUDE.md. `.github/workflows/tests.yml` (CI: the holdout gate, `validate_config.py`, `run_tests.py`) is not named either | `ls deploy/trading_bot` (7 files) |
| CLAUDE.md:13-14 | "`run_tests.py` (runs the bot's, the recorder's and the cards' test suites)" | True: 3 suites (`run_tests.py:91-95`). But the recorder suite it runs is `strategy-research/tools/recorder/tests`. The second, diverging copy in `deploy/kraken_recorder/recorder/` has its own `tests/`, and no suite runs those | `diff -rq` of the two copies: 6 or more files differ |
| CLAUDE.md:14 | `live_preparation/` "one card per stage, `00_plan.md` first" | Besides the 7 stage cards it holds 21 feature cards (`02_*`, `03_*`), a README index, `coin_choice.md`, and 9 work folders | `ls live_preparation` |
| CLAUDE.md:20 | "`run_idea` (one idea through steps 3 to 7)" | run_idea also calls: chart files, the judge (`reasoning/check`, when the run serves a need), the common record (step 9), the similarity check, the unseen test, and the portfolio update (`combine/helper/update.py`) | `orchestration/run_idea/helper/run_idea.py:267-383` (`j.step` names: step3_plan, step4_backtest, step5_verdict, step6_check, chart_files, judge, common_record, similarity_check, step7_*, unseen_test, portfolio_update) |
| CLAUDE.md:21 | "`run_brief` (a brief's ideas, then the loop)" | run_brief also takes `--theme` / `--source` (step 1 writes the brief), `--target-box` (a direction), `--need` (a reasoning campaign) and `--data-use` | `orchestration/run_brief/helper/run_brief.py:162-175` |
| CLAUDE.md:22-24 | "`ideas_similarities_check` (called by hand for now)" | **False.** run_idea calls it for every confirmed idea | `run_idea.py:337-338`; `run_idea/card.md:32`; topic 41's status line |
| CLAUDE.md:17-27 (whole paragraph) | the workflow = steps 1-7 plus `run_idea`, `select_next`, `loop`, `run_brief`, `unseen_test`, `ideas_similarities_check`, `components` | **Not described:** (1) the reasoning layer `steps_cards/reasoning/` (22 folders). Today's chain is facts → why → need → direction → research run (`run_brief --need`) → the judge (`check/`, called inside run_idea). (2) The orchestration functions `combine` (portfolio versions v1 to v24, final test), `common_record` (step 9), `portfolio_analysis`, `forward_record`, `regime_or_strategy`, `night_merge` and `research_loop` (the last named only in a hard rule). (3) Steps 8 to 13 of `common/data_use.md` (common record, versions, the final test). (4) `run_viewer/`. (5) `components/INDEX.md`, `components/builds/` (159 build folders) and `journal.jsonl`. (6) `runs/` (the run records, 143 files). | `ls steps_cards/reasoning steps_cards/orchestration`; `check/card.md:5` "why → need → direction → (the research run) → the judge" |
| CLAUDE.md:26 | "`steps_cards/common/` (shared definitions)" | It also holds code (`lib.py`, `regime.py`, `portfolio_book.py`, `pinned.py` and others), 14 test files and 3 data files | `ls steps_cards/common` |
| CLAUDE.md:35 | "the bot's tests (from its folder: 4 fail from the root)" | **Untested** (no pinned venv here). No run record measures a from-root count. The latest records give from-folder counts only | `runs/TOPIC62_STABLE_BARS_BUILD_RUN.md:178` "The bot: 1,727 passed, 8 skipped, 0 failed" |
| CLAUDE.md:45 | "Do not write to `research/TRIALS.csv`" | No `research/` folder and no TRIALS file exist anywhere (the ban still makes sense; the path names nothing) | `git ls-files \| grep -i trials`: empty |
| CLAUDE.md:82 | "Records stay small: only the summaries of a run are committed." | Summaries per window, as the step 4 `.gitignore` says, but 1,672,550 of the repository's 1,747,497 tracked files sit under `04_backtest/` (13 GB on disk). See "found" | `git ls-files \| wc -l`; `04_backtest/.gitignore` |
| CLAUDE.md:31-33, 37-39, 50-52 | the commands, `pinned_environment.md`, `components/builds/`, `conductor.py approve`, `research_loop/card.md` rule 11 | **True**: every path exists; rule 11 is at `research_loop/card.md:92`; `approve` is in `conductor.py:9,164` | `ls` |

### 1b. `strategy_designer_v2/README.md`
| file:line | the sentence or entry | what is true today | evidence |
|---|---|---|---|
| README.md:3-4 | "The workflow lives in `steps_cards/`: one card per step (`01_brief` to `07g_patterns`), shared definitions in `common/`, and the functions that chain the steps in `orchestration/`." | `steps_cards/` also holds `reasoning/`, `components/`, `run_viewer/`, `runs/` and `topics/`, none named. There is no 07f (`07f_real_and_profitable` was removed; topics 08, 40 and 41 still cite it) | `ls steps_cards` |
| README.md:7-8 | "It is in git at commit `0594a78`" | Cannot be checked here (shallow clone) | `git cat-file`: invalid object |

### 1c. The `steps_cards/` root: `HOW_WE_DESIGN_A_CARD.md` (there is no index file at the root)
| file:line | the sentence or entry | what is true today | evidence |
|---|---|---|---|
| HOW_WE_DESIGN_A_CARD.md:52-53 | a named run's "run brief ... is `steps_cards/runs/<NAME>_RUN.md`" | 16 of the 127 run names (`<name>_run` folders in the steps and orchestration) have a record of that name; 111 do not (all `loop2026*`, `night2026*`, `night3_*` to `night11_*` runs) | name match `runs/$(upper name)_RUN.md` |
| HOW_WE_DESIGN_A_CARD.md:49-50 | "the exercise folders are then removed ... so every step has the same layout" | 4 reasoning steps keep an `exercise_run/`: `read_test`, `challenge`, `diagnosis`, `plan_test` | `find -name 'exercise*'` |

### 1d. `orchestration/README.md` and two function cards
| file:line | the sentence or entry | what is true today | evidence |
|---|---|---|---|
| orchestration/README.md:9-21 (table) | one row per function | `combine/` and `common_record/` (each with card.md and helper/) have no row | `ls orchestration` |
| orchestration/README.md:16 | ideas_similarities_check: "who reads it and whether `run_idea` calls it: open (topic 41)" | run_idea calls it | `run_idea.py:337-338` |
| orchestration/README.md:21 | research_loop: "built 2026-12-02 ...; **not launched**" | Launched: 4 campaigns with journals. `night20261203` and `loop20261203b` launched runs. `loop20261206` launched runs with `variety: alternate`. `loop20261203` stopped before any launch | `orchestration/research_loop/*_campaign/journal.jsonl` ("kind": "launch") |
| orchestration/combine/card.md:1 | title "(designed 2026-11-25; not built)" | Built: `combine.py`, `update.py`, `final_test.py`; versions v1 to v24 | the same card at :57 "built 2026-11-26" and :186 "Built 2026-12-01"; `ls combine/portfolios` |

### 1e. `reasoning/README.md` and the reasoning cards (the layer CLAUDE.md does not describe)
| file:line | the sentence or entry | what is true today | evidence |
|---|---|---|---|
| reasoning/README.md:3-4 | "Its chain (why → need → how → box → theme, then the judge)" | how, box and theme were replaced on 2026-12-16 by `direction/`. Today's chain is facts → why → need → direction → research run → check | `direction/card.md:3-5`; `how/`, `box/`, `theme/` card.md:3 "Replaced 2026-12-16 by `../direction/`"; `check/card.md:5` |
| reasoning/README.md:24-33 | "The layer in four steps": `diagnosis/`, `hypotheses/`, `room/`, `rank/`, chain `directions/` | Superseded: `facts/` replaces `diagnosis/` (`facts/card.md:4`), `need/` replaces `room/` (`need/card.md:6`). The folders `facts/`, `why/`, `need/`, `direction/` and `check/` are not named anywhere in the README | `grep` for these folders in README: no match |
| reasoning/README.md (all) | which folders are current | Of the 22 folders, 6 cards say "replaced" or "kept until the clean-up list" (box, how, theme, room via need, directions, and diagnosis via facts). plan_test, read_test, challenge and cycle are "earlier design" (README:35-36). The README has no current/obsolete map | card headers |
| reasoning/why/card.md:4-5 | "the step after is the need (`../room/card.md`)" | The need is `../need/card.md` | `need/card.md:6` |
| reasoning/need/card.md:6 | "the step after is the how" | It is the direction | `direction/card.md:3-6` |
| reasoning/facts/card.md:3-4 | "the layer goes fact → why → need → how" | → direction | as above |

---

## Part 2. `steps_cards/topics/`

### 2a. Index entries
| file:line | the sentence or entry | what is true today | evidence |
|---|---|---|---|
| topics/README.md:4 | "`NEXT_STEPS.md` is the one list: ... every topic (its last two sections: open topic cards, closed topics)" | 23 of the 75 topic cards are in neither table: 02, 09, 10, 11, 12, 14, 37, 44, 47, 52, 53, 54, 55, 57, 58, 59, 60, 61, 62, 65, 73, 74, 75. Of these, 20 are not linked from NEXT_STEPS at all; 73, 74 and 75 are linked only from lines A37 to A39 | table parse of NEXT_STEPS.md:74-132 |
| topics/README.md:7-8 | a noted topic gets "a row in `NEXT_STEPS.md`" | Not done for the 23 above | as above |
| topics/README.md:14-16 | "A topic's working files ... in a folder `NN_review/` next to its card" | 13 review folders. `08_review/` holds COMBINE_TEST_RUN's script and configs, cited by topic 44, not topic 08. `57_review/` (1,081 files) holds the working files of 22 run records (`a2`, `b15`-`b21`, `regime`, `regime_retest` (970 files), `short_ideas`, `weak_years`), so those are run folders kept in a topic folder | `topics/44_...md:120`; `grep -l 57_review runs/*.md` (22 records) |
| NEXT_STEPS.md:15-24 | the status words (DECIDE, GO?, REVIEW, RUNNING, AFTER, PARKED, DONE) | Also used and not defined: **MEASURED** (:43), **MERGED** (:71), **OPEN** (:63) | `grep` of the status cells |
| NEXT_STEPS.md:24 vs :31, :64 | "DONE: removed at the next clean-up" | E28 is DONE since 2026-12-09 and still listed (twice: :31 and :64) | |
| NEXT_STEPS.md:26-34 | "Now, in order (the designer, 2026-12-09)" | Stale by 8 days. It has nothing on A36 to A39, the reasoning v2 (2026-12-13) or the loss-remediation chain (2026-12-16). Item 4, "parked until the live start (2026-12-09)", is past its date | the lines' dates |
| NEXT_STEPS.md:29 | topic 72 "built the night of 2026-12-09; since R4 ... it gives research directions" | Rebuilt on 2026-12-13 (v2: diagnosis, hypotheses, room, rank) and again on 2026-12-16 (facts, why, need, direction, check: "a loss-remediation workflow") | `reasoning/README.md:3,24` |
| NEXT_STEPS.md:36 | "`live_preparation/06_live.md` (stage 6; first live order 2026-12-09)" | 06_live.md says "specification in discussion ... Nothing built", no real order sent; `live_preparation/README.md:42` and `00_plan.md:28` say the same | contradiction between documents; the repository cannot tell which is true |
| NEXT_STEPS.md:51 | A37: "reopen after the reasoning layer's need and how steps" | The how step was replaced by direction (2026-12-16) | `how/card.md:3` |
| NEXT_STEPS.md:86 | T31 listed as an open topic card | Card status: "decided 2026-11-24 (built: 795d4409a6, caf071fb1b)" | `31_...md:3` |
| NEXT_STEPS.md:93 | T67 "measured 2026-12-07 ...; the designer's proposals ... await the operator" | Card status: "dispatched 2026-12-07 to its own session" | `67_...md:3` |
| NEXT_STEPS.md:95 | T72 "being built (2026-12-09 night)" | Built, reframed and rebuilt (see :29) | `72_...md:3` "built" |
| NEXT_STEPS.md:96 | T71 "reopens now (live start 2026-12-09)" | Card still "parked ... to reopen after the live start" | `71_...md:3` |
| NEXT_STEPS.md:115 | closed 34: "built into the steps" | Card status: "open (designing)" | `34_...md:3` |
| NEXT_STEPS.md:118 | closed 41: "its reader and its call by run_idea to decide" | run_idea calls it; the card's own status says so | `run_idea.py:337`; `41_...md:3` |
| NEXT_STEPS.md:132 | closed 70: "built and merged 2026-12-07" | Card status: "built and proven on `f10-leverage`; merging into master: the operator's go" (master cannot be checked here) | `70_...md:3` |
| NEXT_STEPS.md:124 | closed 51: "merge into master: the operator's go" | Not checkable here (no master ref in this clone) | `git branch -a`: 2 branches only |

### 2b. Topic cards still marked open (or "to build" / "not launched") whose subject exists today
| topic:line | status written | what exists | evidence |
|---|---|---|---|
| 10:3 | open: several coins in one bot | The bot runs a portfolio on 24 coins (backtest, mock, paper, live mode) | `live_preparation/02_bot_portfolio.md` (built), `trading-bot/portfolios/v8_24coins/` |
| 11:3 | open: hosting the bot ("runs on the operator's PC today") | Hosted on netcup since 2026-12-06; connectivity run passed 2026-12-08 | `live_preparation/04_hosting.md:5`, `deploy/trading_bot/` |
| 12:3 | open: live operations (failure, stop, restart, crash, notification) | Specified and built | `live_preparation/03_operations.md`, `03_safety_stop.md`, `deploy/trading_bot/healthcheck.sh` |
| 14:3 | open: a viewer of the live bot | In part: a `status` command and a health-check exist; no viewer found | `deploy/trading_bot/status.py` |
| 44:3 | "open (design direction decided; nothing built)" | `combine` built, versions v1 to v24, one bot runs the portfolio | `orchestration/combine/`, `live_preparation/02_bot_portfolio.md` |
| 60:3 | "built, not launched" | Launched 3 times | the `research_loop/*_campaign` journals |
| 61:3 | "built ..., not yet launched" | Launched in `loop20261206_campaign` with `"variety": "alternate"` | `campaign.json` |
| 72:3 | "decided to build ...; built" | Built three times (2026-12-09, 12-13, 12-16) | `reasoning/` |
| 58:3 | "built ... awaiting the designer's proof" | The build record has a proof table | `runs/A18_BUILD_RUN.md:50` |
| 65:3 | open: "a question of the coin choice, F4" | F4 decided (24 coins) and removed from NEXT_STEPS on 2026-12-09 | `NEXT_STEPS.md:68`, topic 69 |
| 07:3 | open: two loops on the components step | Overtaken: loops run in parallel (up to 8 slots), each on its own branch, and night_merge merges the components file class by class | `loop20261203b_campaign/campaign.json` slots 8; `orchestration/README.md:17` |
| 09:3 | open: futures candles and the short side | In part: the funding cost was measured | `live_preparation/01_funding_check.md` |
| 37:3 | open (parked): long runs past the 2-hour limit | In part: sessions keep themselves awake, and a stalled run stops | `runs/LOOP_RUN_KEEPALIVE_STALL_BUILD_RUN.md` |
| 13:3 | open: research viewer, round 2 | The viewer exists but is stale: `runs.html` holds 33 of 127 runs; `current_state.md` was measured 2026-11-17 on 11 runs | `run_viewer/` |

### 2c. Naming convention of `topics/` (counted)
| Pattern | Count | Names |
|---|---|---|
| `NN_kebab-title.md` (topic card) | 75 | 01 to 75; no gap, no duplicate number |
| `NN_review/` (working-files folder) | 13 | 08, 30, 33, 34, 36, 40, 41, 44, 45, 47, 49, 51, 57; each has a card with the same number |
| other files | 3 | `NEXT_STEPS.md`, `README.md`, `TEMPLATE.md` |
| exceptions to the pattern | 0 | the only shared number is 08: card `08_proven-...md` plus folder `08_review/` (which serves topic 44) |

Contents of the review folders: 08 (5 files: combine test script and configs), 30 (24: STORYLINE, WORKFLOW_REVIEW, sims), 33 (14: `duration/` round 1 files 1-9, round 2 files 10-14), 34 (3: book_diagnosis), 36 (2 sims), 40 (1), 41 (2), 44 (34: combination drafts, night 4 and night 7 portfolio maps), 45 (7), 47 (55), 49 (11), 51 (4), 57 (1,081: the run folders listed in 2a).

---

## Part 3. `steps_cards/runs/`

### 3a. `runs/INDEX.md`
| file:line | the sentence or entry | what is true today | evidence |
|---|---|---|---|
| runs/INDEX.md:7 | "A new file adds its line here." | 32 records are not listed (excluding INDEX and TEMPLATE): B24_BUILD_RUN, BACKTEST_COST_OVERRIDE_BUILD_RUN, BOX_PEERS_CALMAR_RUN, COIN_CHOICE_REPLAY_RUN, DATA_2026_16_COINS_RUN, DATA_HOURLY_9_COINS_RUN, F4_COIN_RANKING_RUN, F4_LIVE_BACKTEST_RUN, F9_FORECAST_SCALE_RUN, LIVE_20261214_H016_RUN, MARKET_REGIME_CHECK_RUN, MASTER_MERGE_E26_RUN, NEED_STEP_RERUN_RUN, NIGHT_20261208_RUN, NIGHT_20261210_REASONING_DIRECTION_RUN, NIGHT_20261217_REPORT, NIGHT_20261217_RUN, NIGHT_20261218_CLEAN_UP_RUN, NIGHT_20261218_RUN, ORDER_FREE_ADMISSION_RUN, OWN_RESULTS_WINDOW_CURVE_RUN, REASONING_E2E_NIGHT_RUN, REASONING_FIRST_CAMPAIGN_RUN, REASONING_LAYER_V2_TEST_RUN, SECOND_REASONING_CAMPAIGN_RUN, STABLE_BARS_SAMPLE_RUN, STAGE5_MOCK_BUILD_RUN, STRATEGY_TRAITS_RUN, VERSION_ON_RECORD_CHANGE_RUN, WHY_RECORDS_RUN, WHY_STEP_NIGHT_RUN, `night20261210_phase_d.md`. Nothing dated after 2026-12-04 is listed, apart from B24 (11-30) and the records of 12-05 to 12-18 | the comparison of 112 index rows with 145 files |
| runs/INDEX.md (rows for TOPIC62_STABLE_BARS_BUILD_RUN.md) | the same file listed twice, with two different texts (the plan, then the rerun's result) | One file | `sort \| uniq -d` |
| runs/INDEX.md:4-6 | Kinds: night, run, measure, build record, handover | A 6th kind, `build`, is used in 6 rows (COMBINE_RULES_ADMISSION_WEIGHTS, COMBINE_RULES_BUILD, REGISTER_ONE_GENERATION, REGIME_CONTRACT, A18_BUILD, B23_BUILD); `build record` is used in 28 | kind counts: run 35, measure 30, build record 28, night 12, build 6, handover 1 |
| runs/INDEX.md | entries with no file | none | |

### 3b. Naming of the records (143 records, excluding INDEX.md and TEMPLATE.md)
| Pattern | Count | Examples / all exceptions |
|---|---|---|
| `<ID>_RUN.md` (not BUILD) | 108 | A17_RUN, NIGHT9_RUN, NIGHT_20261208_RUN, LIVE_20261214_H016_RUN |
| `<ID>_BUILD_RUN.md` | 16 | A18_BUILD_RUN, B24_BUILD_RUN, STAGE5_MOCK_BUILD_RUN |
| `BUILD_<ID>.md` (prefix, no _RUN) | 12 | BUILD_A12, BUILD_A4_COMMON, BUILD_A9, BUILD_B10, BUILD_IDEA_SIDES |
| upper case, no `_RUN` | 6 | ENGINE_E12, HANDOVER_2026-11-28, NIGHT3_4H_DATA, NIGHT5_PATHS, NIGHT_20261217_REPORT, NIGHT_RULES |
| lower case | 1 | `night20261210_phase_d.md` |
| Night records, 3 date styles | | NIGHT3_RUN ... NIGHT11_RUN (by number); NIGHT_20261208_RUN (by date); NIGHT_RUN, NIGHT_1H_RUN, SECOND_NIGHT_RUN, HOLDING_NIGHT_RUN, NIGHT_ADMISSION_GAIN_RUN, NIGHT_LOOP_AIM_RUN and others (by subject) |
| Build records, 3 styles | | `BUILD_X.md` (12), `X_BUILD_RUN.md` (16), and `kind: build` records named `X_RUN.md` (COMBINE_RULES_ADMISSION_WEIGHTS_RUN, REGISTER_ONE_GENERATION_RUN, REGIME_CONTRACT_RUN) |

### 3c. The sub-folders of `runs/` (70)
| Rule | Count | Folders |
|---|---|---|
| lower case of the record minus `_RUN.md` | 52 | `box_peers_calmar` ↔ BOX_PEERS_CALMAR_RUN, `night_20261217` ↔ NIGHT_20261217_RUN; among them 9 build records whose folder keeps `build` (`a18_build`, `b23_build`, `b24_build`, `final_test_report_build`, `loop_alternating_variety_build`, `merge_mechanics_build`, `research_loop_build`, `topic62_stable_bars_build`, `pinned_python_build`) |
| lower case of `BUILD_X.md` | 7 | `build_a12`, `build_a4_join`, `build_b10`, `build_b11_b12`, `build_b2_1`, `build_b_join`, `build_idea_sides` |
| record `X_BUILD_RUN.md`, folder drops `build` | 5 | `backtest_cost_override`, `direction_by_money`, `direction_every_window`, `regime_or_strategy_tool`, `stage5_mock` |
| record adds `_NIGHT` | 1 | `reasoning_e2e` ↔ REASONING_E2E_NIGHT_RUN |
| **no record of that name** | 5 | `f10_leverage` (cited by `common/leverage.md`, topic 70); `f4_coin_choice` (cited by F4_COIN_RANKING_RUN, F4_LIVE_BACKTEST_RUN); `f5_sizing` (cited by the F4 records, `common/sizing.md`, `live_preparation/03_coin_scaling.md`); `hold2_parts` (cited by HOLD2_AND_PILOT_RUN); `topic63_rule2_evidence` (cited by `combine/card.md`, topic 63) |
| folder not cited by its own record | 1 | `night_20261218/` (prompts for the night's sessions; NIGHT_20261218_RUN.md does not name it) |
| largest | | `replay_followup/` 605 tracked files, `f9_forecast_scale/` 169, `night_test_entry_day_box/` 60 |
Also: run working files are kept outside `runs/` too: `topics/57_review/` (22 records) and `topics/08_review/` (COMBINE_TEST_RUN).

---

## Part 4. The root
| file:line | the sentence or entry | what is true today | evidence |
|---|---|---|---|
| deploy/ | (CLAUDE.md:13 names only `kraken_recorder/`) | `deploy/kraken_recorder/` (6 files + its own `recorder/` copy with `tests/`) and `deploy/trading_bot/` (7 files): 40 tracked files | `git ls-files deploy` |
| run_tests.py:2, :60-61 | "runs BOTH suites"; usage "both suites" | It runs three: trading-bot, recorder, cards | `run_tests.py:91-95` (`SUITES`) |
| run_tests.py:45-56 | the CWD constraint of `strategy-research/workflow/...` "three tests ... fail" from the root (measured 2026-08-15) | That suite is no longer run (the docstring's own :12-15 says so). The paragraph describes the earlier setup, which :15 admits | `run_tests.py:12-15` |
| live_preparation/README.md:17 | "Status (2026-12-04)" column | Stale: `03_coin_scaling.md` "not merged" (topic 66: merged, master `01a4dcfe720`; the card itself :7 still says "merging into master stays the operator's go"); `05_mock_paper_trading.md` "open" (card: "done 2026-12-08"; `00_plan.md:27` the same) | the cards' status lines |
| live_preparation/README.md:16-49 | the card and folder lists | Not listed: `coin_choice.md` (built 2026-12-07); folders `04_hosting/`, `coin_choice/`, `leverage_cap_proof/`, `sizing_factors_proof/` | `ls live_preparation` |
| live_preparation/00_plan.md:3 | "Nothing here trades" | See CLAUDE.md:5 (contradicted by NEXT_STEPS:36; agreed with 06_live.md) | |
| strategy-research/CLAUDE.md:3 | "The root `CLAUDE.md` hard rules (secrets, no lookahead, sealed holdout, no trial ledger)" | The root's hard rules have no sealed-holdout rule (they are: secrets, lookahead, trial ledger, shared code, merging) | `CLAUDE.md:41-53` |
| strategy-research/CLAUDE.md:7-13 | the same "still live: tools/recorder and holdout_date_gate.sh" | Also read today: `config/campaign_config.yaml`, `workflow_artifacts/schemas/`, `config/holdout_gate_exemptions.txt`, `config/requirements-mac.txt` (see 1a) | as in 1a |
| strategy-research/tools/ | `holdout_date_gate.sh` | Exists (14 KB), run by CI (`tests.yml:60`); the recorder exists and is run by `run_tests.py` | `ls` |
| archive/ | (one line) | `SESSION_LOG.md` and `guided_tour/` (102 files, the earlier guided tour): 103 tracked files, read only | `git ls-files archive` |

---

## Found, not documentation
| What | Evidence |
|---|---|
| Two diverging copies of the Kraken recorder (`strategy-research/tools/recorder/`, `deploy/kraken_recorder/recorder/`); only the first one's tests are run | `diff -rq`; `run_tests.py:94` |
| `run_viewer/runs.html` shows 33 of the 127 runs; `current_state.md` was measured 2026-11-17 | `grep -o '_run' runs.html` |
| `forward_record/v4`: 0 days recorded since 2026-11-27 (`days.csv` has its header only); no later version has a forward record | `forward_record/v4/days.csv` (1 line) |
| `components/builds/`: 159 class folders plus `not_built/` (9 run folders), which is not in the card's storage tree; `VolatilityMedianAgeComponent` was built by hand (B23) and has no INDEX line (by design, its answer.md says) | `components/card.md:154-166`; `components/INDEX.md` |
| `common/README.md` omits `portfolio_gap.md`, `unseen_coins.md`, `portfolio_gap.py`, `earlier_idea_sides.py/.json`, `universe_measure_2026-11-28.csv` | `grep` per file |
| 04_backtest: 1,672,550 tracked files (96 % of the repository; 980k json, 488k csv, 102k gz, 98k txt) | `git ls-files` |
| Two "need" cards (`reasoning/room/` and `reasoning/need/`) and two "judge" folders (`reasoning/judge/`, the operator's tool, and `reasoning/check/`, "the judge" of the chain) | card titles |
| Every reasoning helper and diagnosis default to `trading-bot/portfolios/v8_24coins/portfolio.json`; the folder also holds v8_12coins, v8_20coins, v8_20coins_coinscaled, v8_20coins_sized and v8_21coins, with no index saying which is live | `ls trading-bot/portfolios` |
| The working tree has one modified file (`runs/NIGHT_20261218_CLEAN_UP_RUN.md`, the clean-up session's own record) | `git status --porcelain` |
| Every campaign.json names `/home/user/venv/bin/python`, which is absent in this container | `ls /home/user/venv` |

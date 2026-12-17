# Audit: step cards, HOW_WE_DESIGN_A_CARD.md and common/*.md against the code (2026-12-17)

Read-only audit of `strategy_designer_v2/steps_cards/` on branch `night20261218-clean-up` (HEAD one commit ahead of
`origin/ccr-6624e33e-aakrpv` at `1ba472b`). Every row was checked against the code or the files on disk. Paths in the
evidence column are relative to `steps_cards/` unless they start with `trading-bot/` or `strategy-research/`.
"Current reasoning chain" means facts → why → need → direction → (research run) → check (`reasoning/check/card.md`
lines 4-5; `reasoning/need/card.md` line 5; `reasoning/direction/card.md` lines 3-5). The earlier designs, kept until
the clean-up list, are diagnosis, hypotheses, room, rank, directions, plan_test, read_test, challenge, cycle, how, box
and theme. judge, replay, information and comparison are the operator's tools.

## Faults that repeat across several cards (each one is also counted in its card's table)
| Fault | Cards | What is true today | Evidence |
|---|---|---|---|
| `../../HOW_WE_DESIGN_A_CARD.md` | 04_backtest line 3; 07_common line 14; 07a, 07b, 07c, 07d, 07e, 07g line 3 | That path resolves to `strategy_designer_v2/HOW_WE_DESIGN_A_CARD.md`, which does not exist. The file is `steps_cards/HOW_WE_DESIGN_A_CARD.md`, so the right path is `../HOW_WE_DESIGN_A_CARD.md` | `ls strategy_designer_v2/` shows only `README.md` and `steps_cards/` |
| "In a run with a target box … one note … the box … Without a box the request is byte for byte as before" | 01_brief 87-92; 02_ideation 120-123; 07_common 133-137; also `common/target_box.md` 60-61 | The note pasted after the brief is the run's whole direction: the box part, then the kinds the portfolio lacks (a variety run), then the kinds of idea. A run given kinds but no box still gets a note. For line 7.d in a run that serves a need, the judge's note is added too | `common/target_box.py:60-67` (`theme_note` = `box_note` + `lacking_note` + `kinds_note`); `07_common/helper/analyse.py:352-353`; `reasoning/check/helper/in_run.py:77-88` |
| Named-run lists in storage trees ("full_data_run/, hourly_run/, validation_run/") | 01, 02, 03, 04, 05, 06 | These are examples only. 97 run folders exist in 01_brief and 121 in 04_backtest. A run's `01_brief/<run>/briefs/` holds copies that `run_brief` makes from the global list `01_brief/briefs/`. Listed as a minor point and not counted again in each card | `orchestration/run_brief/helper/run_brief.py:26,127-129` |

## HOW_WE_DESIGN_A_CARD.md (2 findings)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 37, 48 | "outputs go side by side in `NN_step/exercise_k/`" | No step folder has an `exercise_k/`. The cards designed this month put their exercises in `exercise_run/`, a `<name>_run` folder | `find -maxdepth 3 -name "exercise*"`: only `reasoning/{diagnosis,plan_test,read_test,challenge}/exercise_run` |
| 52-53 | "its run brief (purpose, pre-registered outcomes, review) is `steps_cards/runs/<NAME>_RUN.md`" | Only 16 of the 121 run folders in 04_backtest have a `runs/<NAME>_RUN.md` of the same name. Loop runs (`loop2026…_rNN`, `night2026…_rNN`) are described in their night's brief (`runs/NIGHT_*_RUN.md`) or in the campaign journal | count over `04_backtest/*_run` against `runs/` |
| 61 | "Push to `ccr-6624e33e-aakrpv`." | **Still true.** It is the working branch: the research_loop campaigns name it (`orchestration/research_loop/*/campaign.json`, `"branch"`), and `origin/ccr-6624e33e-aakrpv` is at `1ba472b`. Today's session works on `night20261218-clean-up` | `git branch -a`; campaign.json |
| layout | the folder tree | Correct but incomplete: a run's `common/` subfolder is not described (step 9's common records: `04_backtest/<run>/common/backtests/`, `06_profitability/<run>/common/checks/`) | `run_idea.py:67`; `06_profitability/demo_run/common/checks/INDEX.md` |

## 01_brief/card.md (3 findings)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 64 | "full_data_run/, hourly_run/, validation_run/ the briefs of a named run (copies with header lines set for that run)" | 97 run folders. Each is a copy made by `run_brief.write_ideas` (`copy_into`) from the global `01_brief/briefs/` where step 1 writes | `run_brief.py:26,103,127-129` |
| 72 | "Example (`briefs/004_bitcoin-leads-altcoins-lagged-response.md` …) Large coins lead small coins…" | That file does not exist. Brief 004 is `briefs/004_large-coins-lead-small-coins.md`, and its theory starts "Price moves in the largest, most liquid coins carry into smaller…" | `ls 01_brief/briefs/004*` |
| 87-92 | "`run_brief` calls this step with `--run` (only for a boxed run …) and code pastes one note … (`theme_note`)" | `--run` is passed when the run has a direction (a box and/or kinds) **or** a data use. The note is the whole direction (box, lacking kinds, kinds), not the box alone | `run_brief.py:105`; `target_box.py:60-67` |

## 02_ideation/card.md (5 findings)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 29 | "`../topics/49_ideas-name-their-regime.md`" | No such file. The topic is `topics/49_ideas-name-their-market-profile.md` | `ls topics/49*` |
| 89, 98 | "`ideas/` created by the helper when it runs (default)"; "Example (`ideas/001-01_rsi-high-extreme-gives-back.md`)" | There is no `02_ideation/ideas/` folder and no such file. The closest real file is `hourly_run/ideas/001-01_rsi-high-extreme-reversal-down.md` | `ls 02_ideation` |
| 100-103 | example header `brief:` + `instruments:` only | Every idea file now has a mandatory `side:` line (and `regime:` when it names one). Code refuses an answer without one | `02_ideation/helper/make_ideas.py:65-67,118` |
| 96, 109 | "Index line format: `NNN-KK_short-name: … [the brief's market lines]`" | The bracket also holds the idea's `bar:` (its own), `regime:` and `side:`, as field 5 (line 72) says | `make_ideas.py:121` |
| 120-123 | "In a run with a target box … code pastes one note … Without a box the request is byte for byte as before" | The note is the run's direction (box, lacking kinds, kinds), so a run given kinds without a box also changes the request | `make_ideas.py:89`; `target_box.py:60-67` |

## 03_test_plan/card.md (2 findings)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 11 | "Step 3 reads only these fields of the idea file: `brief`, `instruments`, `bar`, `period`, `Idea:` and `Consequence:`" | It also reads the idea's `regime:` line (it builds the regime), and the brief's `side:` line from the brief | `common/lib.py:219-220` (`IDEA_HEADER_FIELDS` includes `regime`); `make_test_plan.py:230-233,299` |
| 184, 189 | "trimmed copies of the originals in `strategy-research/docs/` … The copies must be refreshed by hand when the originals change" | `strategy-research/docs/` has no strategy config guide or component catalogue under these names (it has `STRATEGY_DESIGN_GUIDE.md` and `COMPONENT_CATALOG.md`; the old guide is `trading-bot/DOC/old_STRATEGY_CONFIG_GUIDE.md`). The component step now edits the catalogue copy in place: it adds a catalogue row for each component it builds | `ls strategy-research/docs`; `components/card.md:23,30,125,170` |
| 67 | "`--scale standard` (the default, until the operator switches it on in `run_idea`)" | **Still true**: `run_idea` passes no `--scale` | `run_idea.py:267-268` |

## 04_backtest/card.md (5 findings)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 3 | "`../../HOW_WE_DESIGN_A_CARD.md`" | broken path (see the first table) | — |
| 39 | chart files: "Used by: the run viewer only; no step reads them (why they cannot leak)" | Code reads them. `run_idea` passes the chart file to the judge (`check.py --chart`). The similarity check rebuilds a confirmed book's returns from them. The common record, unseen_test, combine (`final_test.py`, `update.py`) and `lib.coin_days` read `chart_bars.csv.gz` | `run_idea.py:309-317,336-338`; `common/lib.py` `coin_days`; grep `chart_bars` in `orchestration/*/helper/*.py`, `reasoning/check/helper/check.py` |
| 37-43 | field 4 (chart files) ends with "Used by: step 5 (verification), step 6 (profitability). Without it: there is nothing to judge." and the index line is also numbered "4." | Those two lines belong to field 3 (the engine's files). Two fields are numbered 4. As written, the chart files say both "run viewer only" and "used by step 5, step 6" | card lines 32-46 |
| 79 | "`windows/` windows files for --windows (… unseen_2026, unseen_2016_2017)" | The folder also holds `research_2016.json`, the 32 research windows of the new data use (`--data-use`) | `ls 04_backtest/windows` |
| 157 | "the repository holds Kraken caches for 19 coins, daily and hourly" | `trading-bot/local_data/` holds daily files for 48 Kraken coins and hourly files for 41 (130 kraken files); `coverage.yaml` lists 48 daily | `ls trading-bot/local_data/kraken_*_1d.csv \| wc -l` = 48; `_1h` = 41 |

## 05_verification/card.md (2 findings)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 177 | "The 15 daily plans of `03_test_plan/plans/`" | `03_test_plan/plans/` does not exist. The fixed inputs are no longer on disk at that path (git history only) | `ls 03_test_plan` |
| 184 | "Exercise 8 and `verdicts/`" | `05_verification/verdicts/` does not exist | `ls 05_verification` |

## 06_profitability/card.md (2 findings)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 94 | "**Trades:** … minus those closed on a window's last bar, per bar of the record." | Per day: trades ÷ the coin-days of the regime, as the card's own line 46 and the rule file say | `06_profitability/helper/check_profitability.py:163` (`trades / days`); `rule.yaml` `trade_frequency_min` "trades per day" |
| 147 | "**No real book has passed yet.** 'Profitable enough' is reached only by the hand-made records." | 569 index lines across the run folders read "profitable enough" (640 `result.json` with that status) | `find 06_profitability -name INDEX.md \| xargs grep -h ": profitable enough" \| wc -l` |

## 07_common/card.md (5 findings)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 10 | 7.d entry: "at most 2 of its 6 measures failed (B12)" | Step 6 has 5 measures since A18 (2026-11-30). The check is `step6_failed_at_most: 2` of those 5 | `06_profitability/helper/rule.yaml`; `06_profitability/card.md:69-80`; `07d_not_profitable/helper/line.yaml` |
| 14 | "`../../HOW_WE_DESIGN_A_CARD.md`" | broken path | — |
| 18 | "the idea it tested (the fields step 3 reads: brief, data lines, Idea, Consequence …)" | `idea_fields` also keeps the `regime:` line | `common/lib.py:219` |
| 74 | "**Id:** `<tested idea id>.<line letter><n>_<short name>`, for example `002-03_price-cross-above-long-sma.d1_above-average-with-rising-month`" | Since 2026-11-23 the id is the tested idea's **lineage code** with no ancestor names, then `.<letter><n>_<short name>`, e.g. `002-03.d1_above-average-with-rising-month` | `common/lib.py:42-45` (`child_id`); `common/idea_created_from.md:123-131` |
| 133-137 (and 16-22) | "every line gets the box … one note … Without a box the request is byte for byte as before" | The note is the run's direction (box, lacking kinds, kinds). In a run that serves a need (`run_brief --need`), line 7.d also gets the judge's answer after it (`in_run.note`). The shared card does not mention that input | `analyse.py:352-353`; `in_run.py:15,77-88` |

## 07a_not_observable/card.md (1 finding)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 3 | "`../../HOW_WE_DESIGN_A_CARD.md`" | broken path | — |

## 07b_inconclusive/card.md (1 finding)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 3 | "`../../HOW_WE_DESIGN_A_CARD.md`" | broken path | — |

## 07c_rejected/card.md (1 finding)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 3 | "`../../HOW_WE_DESIGN_A_CARD.md`" | broken path | — |

## 07d_not_profitable/card.md (2 findings)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 3 | "`../../HOW_WE_DESIGN_A_CARD.md`" | broken path | — |
| 12 | "it fails **at most 2** of step 6's 6 measures" | Step 6 has 5 measures | `06_profitability/helper/rule.yaml` |
| 62-63 | "The only step 7 line that reads the judge's answer … `in_run.py`, `note`" | **True**: `READERS = ("07d_not_profitable",)`, and the note is empty unless the judge says the idea reduces the cause | `in_run.py:15,77-83` |

## 07e_profitable_unproven/card.md (1 finding)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 3 | "`../../HOW_WE_DESIGN_A_CARD.md`" | broken path | — |

## 07g_patterns/card.md (1 finding)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 3 | "`../../HOW_WE_DESIGN_A_CARD.md`" | broken path | — |
| 25-26 | `call_patterns`, `discovery_call` | **True** | `run_idea.py:162`; `select_next.py:267` |

## common/README.md (7 findings)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| index | (the table of files) | 6 files in `common/` are not listed: `unseen_coins.md`, `portfolio_gap.md`, `portfolio_gap.py`, `earlier_idea_sides.py`, `earlier_idea_sides.json` and `universe_measure_2026-11-28.csv`. No listed file is gone | `ls common/` against the table |
| 69 | `idea_category.md`: "**no step reads it yet** … the census B21; no step yet" | `target_box.category_words` reads its tables for the kinds and lacking-kinds notes pasted into steps 1, 2 and 7. `idea_category.py` is called by step 3 (the category record), `run_idea`, the portfolio's analysis, the components step and `night_merge` | `target_box.py:80-86`; `make_test_plan.py:26,311` |
| 70 | `data_available.md` "Read by: step 7.b" | Also read by 7.a (`{{DATA_AVAILABLE}}` in its line prompt), by `analyse.py` (the coins allowed in a `same-idea-on:` block), by `target_box.available_information` and by `reasoning/information` | `07a_not_observable/helper/line_prompt.md`; `analyse.py:209`; `target_box.py:152` |
| 81 | `target_box.md`: "the rule that chooses it (share of market days on the 25 portfolio coins / (1 + strategies naming it exactly))" | Since 2026-12-02, `auto` chooses by the money left, divided by (1 + failed tries). The share rule is used only when the last version has no analysis | `common/direction.md:10-15,35-51,97-106,120` |
| 91 | `direction.md` "Read by: `run_brief --target-box`, steps 1, 2 and 7, `run_idea`" | Incomplete: it also holds the reasoning layer's "A research direction" (line 186), cited by `reasoning/direction/card.md`, `plan_test`, `cycle` and `directions` | refs grep |
| 93-99 | `hypothesis.md`, `comparison.md`, `change.md`, `reasoning_cycle.md`, `trading_principles.md`, `replay.md`: "in force … read by the reasoning layer" | No step of the current reasoning chain (facts, why, need, direction, check) cites any of these notions. They are read only by the earlier designs kept until the clean-up list, and by the operator's tools (judge, replay, information). See the table below | `reasoning/check/card.md:4-5`; imports of `reasoning/{facts,why,need,direction,check}/helper/*.py` |
| 100 | `portfolio_book.py` "Read by: `../reasoning/comparison/`, `../reasoning/judge/`" | Also imported by the current chain: `facts.py`, `why.py`, `why/decisions.py`, `check.py` | imports in those files |

## Other common/*.md (11 findings)
| file:line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| `data_use.md:3-4` | "part 6 nearly done; **part 7, the watched pilot, not run**" | The pilot ran (pilot A4). The same card says so at line 8 ("after the pilot") and line 58 | `runs/PILOT_A4_RUN.md`; `data_use.md:8,58` |
| `data_use.md:181` | Open 1: "The number of research coins per run: 8 (proposed)" | Decided: 12 since 2026-11-28 | `data_use.md:44-49`; `common/coins.py:26` `RESEARCH_SIZE = 12` |
| `data_available.md:4,9-15` | "daily and hourly bars for the 19 coins (daily to 2026-11-17, hourly to 2025-12-31)" and the per-fold lists (19 coins) | 48 coins have daily files (BTC to 2026-11-26) and 41 have hourly files (BTC to 2026-11-17). The fold lists name only the first 19 | `trading-bot/local_data/kraken_*`; `tail -1 kraken_BTCUSD_1d.csv`, `_1h.csv` |
| `unseen_dates.md:88` | "`unseen_2026` … the 19 Kraken coins" | 48 Kraken coins have daily data | same |
| `unseen_coins.md:105` | "the Kraken coins of the data (… 19 coins today)" | 48 (`coverage.yaml` lists 48 `kraken_*USD_1d`) | `grep -c "kraken_.*USD_1d" trading-bot/local_data/coverage.yaml` |
| `regime.md:312-313` | "A run's target box (`target_box.md`) is chosen from the map, counting only the strategies whose idea names the box's regime exactly" | It is chosen by the money left (since 2026-12-02). The map count is the fallback when the last version has no analysis | `direction.md:10-15,94-95,120` |
| `target_box.md:60-61` | "`make_brief.py --run`, which `run_brief` passes only for a boxed run" | `--run` is passed for any run with a direction (box or kinds) or a data use | `run_brief.py:105` |
| `idea_category.md:3-4` | "No step reads it yet: what it is used for is the operator's next decision." | `target_box.category_words` reads it into the theme notes of steps 1, 2 and 7 (kinds and variety runs), and the category is recorded by step 3 for every plan | `target_box.py:80-86`; `idea_category_record.md:27` |
| `hypothesis.md:3-5` | "The design below: decided 2026-12-13 …; **built: not yet.** Until the layer is rebuilt on it … the layer's code reads the earlier frame" | It was built on 2026-12-13 (`reasoning/hypotheses`, `room`, `rank`, `directions`: "built 2026-12-13 on the decided design"). Since 2026-12-16 the current chain (facts → why → need → direction → check) uses neither the decided part nor the earlier frame. Only the earlier designs read it (`lib.frame_aspects` for read_test and diagnose) | `reasoning/hypotheses/card.md:1`; `reasoning/README.md:24`; `common/lib.py:335-345` |
| `reasoning_cycle.md:53` | "The research directions, ranked (… decided 2026-12-13 …; **built: not yet**)" | Built as `reasoning/rank/` on 2026-12-13. That step is itself now an earlier design (`directions/` "kept until the clean-up list") | `reasoning/rank/card.md:1`; `reasoning/directions/card.md:6` |
| `direction.md:186-209` | "A research direction … Written by the reasoning cycle as `reasoning/cycle/<campaign>_run/directions/<H>.json` …; Written only from a supported hypothesis …; Ranked by its gap size"; position from `hypothesis.md`, need from `reasoning/room/card.md`, gap from `portfolio_gap.md` | Today the layer's direction is `reasoning/direction/` (2026-12-16). It reads why and need, writes `direction/<C>_run/direction.json`, `direction.md`, `research.txt` and `command.md` (the requirements and their words), gives no box by default and has no ranking. The run is launched with `run_brief --need C`, and the judge (`reasoning/check`) then answers for each idea | `reasoning/direction/helper/direction.py:1-15,99-108`; `run_brief.py:175-176,192`; `reasoning/check/card.md:4-5` |

## common/*.md: who uses each today
| file | used by (current code / cards) | status |
|---|---|---|
| `README.md` | the index (CLAUDE.md points to `common/`) | 6 files missing; rows 69, 70, 81, 91, 93-100 out of date |
| `backtest_record.md` | pasted by steps 3, 5, 7 (`make_test_plan.py`, `make_verdict.py`, `analyse.py`) | current |
| `change.md` | `reasoning/judge` (operator's tool), `reasoning/replay`; earlier-design cards | operator's tool only; no current step |
| `coins.md` | `coins.py`, `make_brief.py`, `run_backtest.py`, `unseen_test`, `combine`, `night_merge` | current (the 2026-11-28 rule is still postponed in the code, as it says) |
| `comparison.md` | `reasoning/comparison/compare.py` (its library functions `falls_of`, `market_regime_prev` and `sources_of` are imported by the current facts, why and check), diagnosis, plan_test, challenge | the notion is used only by earlier designs; its code is still imported by the current chain |
| `contribution.md` | `portfolio_analysis`, `regime_or_strategy` | current |
| `data_available.md` | lines 7.a and 7.b (prompt), `analyse.py` (allowed coins), `target_box.available_information`, `reasoning/information` | current; content stale (19 coins) |
| `data_use.md` | `run_brief`, `run_idea`, steps 1, 4, 5, 7, `coins.py`, `lib.py`, `common_record`, `combine`, `reasoning/facts`, `why/decisions` | current; status line and Open 1 stale |
| `direction.md` | `target_box.py`, `run_brief`, `run_idea` (`in_kinds`), `research_loop`, `portfolio_analysis`, `combine/boxes.py`; its last section cited by `reasoning/direction/card.md` and earlier designs | current; "A research direction" section describes the earlier design |
| `engine_changes.md` | no code and no card (README only) | reference; last line 2026-11-20 |
| `explore_and_check.md` | `lib.py`, `analyse.py`, `make_verdict.py`, `run_brief` card | current |
| `forecast.md` | step 3 (`make_test_plan`, `forecast_scale`), step 5, `bets.py` | current |
| `hypothesis.md` | earlier designs only: diagnosis, hypotheses, room, read_test, challenge, plan_test, cycle, directions (`lib.frame_aspects`) | **not used by the current chain**; status line false ("built: not yet") |
| `idea_category.md` | `target_box.category_words` (steps 1, 2, 7 notes), `idea_category.py`, components, portfolio_analysis | current; "no step reads it yet" false |
| `idea_category_record.md` | step 3, `run_idea`, `common_record`, `portfolio_analysis`, `components` | current |
| `idea_created_from.md` | `lib.py` (`idea_code`, `child_id`), `select_next`, `run_viewer`, line 7.d | current |
| `idea_definition.md` | steps 2 and 7 prompts (`{{IDEA_DEFINITION}}`), `reasoning/information` | current |
| `information.md` | `reasoning/information` (catalogue, operator's tool); hypotheses, cycle (earlier) | operator's tool only |
| `leverage.md` | `live_preparation/03_safety_stop.md`, `03_bot_parameters.md`, `04_hosting.md`; `portfolio_book.py` comment | current (live preparation) |
| `measures.md` | steps 3, 5, 6, 7, `idea_size.py`, `select_next`, `ideas_similarities_check`, `combine`, `reasoning/why/chain.py` | current |
| `period.md` | `portfolio_analysis`, `combine` (`final_test`, `addition`), step 6 | current |
| `pinned_environment.md` | every helper (`pinned.ensure()`) | current |
| `portfolio_gap.md` | `diagnose.py`, `cycle.py` (earlier designs); `direction.md`'s research-direction section | earlier designs only; not in README; status "proposed, awaiting the operator" |
| `reasoning_cycle.md` | cycle, read_test, challenge, rank (earlier designs) | **not used by the current chain**; "built: not yet" false |
| `regime.md` | steps 1 to 7, `regime.py`, combine, portfolio_analysis, regime_or_strategy, similarity register | current; line 312 stale |
| `replay.md` | `reasoning/replay` (operator's tool; four parts built in `helper/parts/`) | operator's tool only |
| `sizing.md` | `combine/helper/sizing.py`, `portfolio_book.py`, `reasoning/why/decisions.py`, `reasoning/check` (via `sizing`), judge, live preparation | current |
| `target_box.md` | `run_brief`, `loop` (`in_box`, taken ideas), steps 1, 2, 7 (`theme_note`), `portfolio_analysis` | current; line 60-61 stale |
| `theme.md` | lines 7.b, 7.c, 7.e, 7.g prompts (`{{THEME}}`), `loop`, `run_brief` | current (it is the brief's theme, a step 7 notion; `reasoning/theme` is an earlier design that also cites it) |
| `trading_principles.md` | challenge, read_test, diagnose, plan_test prompt (earlier designs) | **not used by the current chain** |
| `unseen_coins.md` | `unseen_test`, `combine/judge_unseen.py`, `run_backtest.py` (`--coins`) | current for the old data use; not in README; "19 coins" stale |
| `unseen_dates.md` | `unseen_test`, `run_idea` (not in data use 2) | current for the old data use; "19 Kraken coins" stale |
| `verdicts.md` | `lib.step5_answer`, `analyse.py`, `make_verdict.py`, `reasoning/why` | current |

## Found, not documentation (faults in rules or code, not fixed)
1. `07_common/helper/analyse.py:209` builds the coins a `same-idea-on:` block may name from the **text** of
   `data_available.md`, which names 19 coins. Lines 7.a and 7.b therefore cannot propose the 29 other coins with data.
2. `07d_not_profitable/helper/line.yaml` comment: "at most 2 of step 6's 6 measures". Step 6 has 5.
3. `orchestration/run_brief/helper/run_brief.py:169-170` `--data-use` help: "the run's 8 research coins". `RESEARCH_SIZE`
   is 12.
4. The current reasoning chain imports code from earlier designs that are kept only "until the clean-up list":
   `reasoning/facts/helper/facts.py:211-212` imports `room` (`room.observations`), and facts, why and check import
   `reasoning/comparison`'s `compare`. Removing those folders in the clean-up would break the current chain.
5. `common/engine_changes.md` has no line after 2026-11-20. Topic 62 (2026-12-04) changed the warm-up the wrapper
   loads (`data_use.md:55,101-102`: it had loaded twice the bars), and nothing records whether results changed.
   Not verified here.
6. `reasoning/README.md` (outside this audit's scope) still presents the four-step layer of 2026-12-13 (diagnosis →
   hypotheses → room → rank, `directions/`) as the layer. The current chain (facts → why → need → direction → check)
   is not in its tables.

Not verified (left out of the counts): `03_test_plan/card.md:266` ("the cause is under investigation by another
agent"), `01_brief/card.md:111` (the account note), the "awaiting the designer's proof" status lines in `regime.md`,
`period.md`, `contribution.md`, `idea_category_record.md` and `direction.md`, and `data_use.md`'s "part 6 nearly done".

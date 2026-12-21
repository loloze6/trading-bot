# Audit: sentences in `strategy_designer_v2/steps_cards/reasoning/` that are no longer true (2026-12-17)

Read-only audit of branch `night20261218-clean-up` (HEAD c49cc4a). Paths are relative to
`strategy_designer_v2/steps_cards/` unless they start with `reasoning/` or `trading-bot/`. "line" is the card's line
number. Test counts: `pytest --collect-only` on the scratch venv (no test run, no backtest, no model call).

Today's chain, as the code reads and writes it: `facts/` (standalone, read by no other helper) and
`why/` (engine records) -> `need/` (reads `why/C_run/chain.json`) -> `direction/` (reads chain.json and
`need/C_run/need.json`) -> research run (`run_brief --need C`) -> `check/` (reads need.json and chain.json; inside a run
through `check/helper/in_run.py`).

## README.md (21 untrue)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 1 | "from the portfolio's gaps to ranked research directions" | The chain ends in one direction per campaign (requirements, words, a `run_brief` command); nothing is ranked | reasoning/direction/helper/direction.py:98-115 |
| 3-4 | "Its chain (why → need → how → box → theme, then the judge)" | facts → why → need → direction → (research run) → check. how, box and theme were replaced by `direction/` on 2026-12-16; facts is missing | reasoning/direction/card.md:3-5; reasoning/how/card.md:3; reasoning/facts/card.md:1-4 |
| 8-11 | "Its one output: research directions ... each ready for run_brief (a theme, a target box), ranked by the gap's size" | The output is `direction.json`, `direction.md`, `research.txt`, `command.md`. No box by default (rule 6). No ranking | reasoning/direction/card.md:17-18, 28; direction.py:105-108 |
| 18-21 | "diagnoses a portfolio version, writes hypotheses ..., tests the cheapest one ... (a comparison), reads the verdict, challenges it" | This is the 2026-12-10 design (`cycle/`). Today's steps write no hypotheses, run no comparison spec and make no model call (all code only) | docstrings: facts.py:1, why.py:1, need.py:1, direction.py:1, check.py:1 |
| 22 | "launched by hand (`run_brief --theme ... --target-box ...`)" | The written command is `run_brief.py --run C_direction_run --theme "$(cat research.txt)" --data-use 2 --budget B --python VENV_PYTHON`. It has no `--target-box` and no `--need` | direction.py:112-115; reasoning/direction/v8coins_run/command.md |
| 24 | "The layer in four steps (the operator's design, 2026-12-13 ...)", the table in lines 26-31 and the command in line 33 | Shown as current, but this design (diagnosis/hypotheses/room/rank/directions) was replaced 2026-12-14..16 by facts/why/need/direction | facts/card.md:3-4; need/card.md:5-6; direction/card.md:3-5 |
| 27 | "1. Diagnosis: `diagnosis/` (`helper/facts.py` ...)" | Today's first step is `reasoning/facts/helper/facts.py`, a different file (`diagnosis/helper/facts.py` still exists). The facts card says it will replace `diagnosis/` | reasoning/facts/card.md:3-4 |
| 29 | "3. The need: `room/`" | The need is `need/` since 2026-12-16 ("It replaces the need of `../room/`") | reasoning/need/card.md:5-6 |
| 35-36 | "The steps plan_test/, read_test/, challenge/ and cycle/ ... belong to the earlier design" | True, but incomplete: diagnosis/, hypotheses/, room/, rank/, directions/, how/, box/ and theme/ are earlier designs too, and nothing here says so | the cards' heads (section "Earlier designs" below) |
| 42 | "the layout of every step: `card.md`, `helper/`, `validation/`, `<campaign>_run/`" | why/, need/, direction/ and check/ have no `validation/` folder | `ls reasoning/{why,need,direction,check}` |
| 43-53 | the table "The functions and steps" | It lists none of the current steps. The README never names facts/, why/, need/, direction/ or check/ | grep of README.md: no match |
| 45 | comparison: "50 tests" | 51 collected | reasoning/comparison/helper/test_compare.py |
| 46 | judge: "11 tests" | 12 collected | reasoning/judge/helper/test_judge.py |
| 48 | diagnosis: "built 2026-12-10: 12 comparisons ...; 8 tests" | The set holds 16 comparisons (the same row also says 16 since 2026-12-11). 9 tests | reasoning/diagnosis/helper/diagnosis_set.json (16 entries); test_diagnose.py |
| 49 | "`../cycle/validation/r4_frame.md`" | From this README, that path points to `steps_cards/cycle/`, which does not exist. The file is `reasoning/cycle/validation/r4_frame.md` | ls |
| 50 | read_test: "15 tests" | 17 collected | reasoning/read_test/helper/test_read_test.py |
| 51 | challenge: "16 tests" | 19 collected | reasoning/challenge/helper/test_challenge.py |
| 53 | replay: "frame built 2026-12-10; the four parts in build" | The four parts are built (`helper/parts/{step5,admission,sizing,regime}.py`). There are 43 tests (7 for the frame, 36 for the parts), and each part has a proof with findings | reasoning/replay/helper/; reasoning/replay/validation/{step5,admission,sizing,regime}.md ("Found"/"What was found") |
| 55-66 | "The contracts (how the steps call each other)" | No command for today's steps. Each step's own docstring gives it: `facts.py --campaign C [--portfolio P]`; `why.py --campaign C [--portfolio P]`; `need.py --campaign C`; `direction.py --campaign C [--budget USD]`; `check.py --campaign C [--key ...] [--chart ...] [--register] [--name N] [--out F]`. The commands listed do match their helpers' argparse | facts.py:237-238; why.py:216-217; need.py:106; direction.py:120-121; check.py:180-185 |
| 70-98 | "The files of a campaign C", "A test id", "A pipeline plan" | These are the 2026-12-10 cycle's files. A campaign today writes facts/C_run/{days.csv, facts.json, facts.md}; why/C_run/chain.{md,json}; need/C_run/need.{json,md}; direction/C_run/{direction.json, direction.md, research.txt, command.md}; check/C_run/<name>.{json,md} | the run() function of each helper (facts.py:229-231; why.py:208-210; need.py:99-100; direction.py:105-108; check.py:173-174) |
| 102-105 | comparison spec: `"filter": {"coins": ..., "sides": ...}` | compare.py also takes `filter.period` (all, before, from) | reasoning/comparison/helper/compare.py:61, 93 |

## facts/card.md (6 untrue)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 3-4 | "the layer goes fact → why → need → how" | Since 2026-12-16 it goes need → direction (the how was merged into it) | reasoning/direction/card.md:3-5 |
| 7-8 | "the why is the next step, and it rests on these observations alone" | why reads no file that facts writes. It reads the engine's full records through `decisions.frame`. No helper reads `facts/C_run/` | why.py:200-210; why/helper/decisions.py:36, 97-108; grep of `*.py` |
| 23-25 | days.csv: "its episode (peak, depth, length, the day's place in it)" | The columns are day, high, under, place, points, losing, market_state, coins, market_return, share_falling, spread, move_vs_usual. There is no length column (lengths are only in facts.json `episodes.deepest`) | reasoning/facts/v8_run/days.csv line 1; facts.py:225-227 |
| 46-49 | days.csv "for the why (it can recount any fact)"; the summaries "for the why. Without them: the why reads raw rows" | The why reads neither file | as line 7-8 |
| 58 | "Each day's pieces add up to the portfolio's day (checked in code)" | facts.py has no such check (its only assert is the final-coin one). The day is built as the sum of the pieces, and a test checks the sum | facts.py:215-217; test_facts.py:43 |
| 71 | "proposes nothing (the need, the how)" | the how is now the direction | direction/card.md:3-5 |

## why/card.md (5 untrue)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 4-5 | "The step before is the facts" | why reads nothing that facts writes; it re-reads the records in the same frame. The card also contradicts itself: line 8 says why is "The first step", and the facts card calls itself "the first step" | why.py:200-210; facts/card.md:1 |
| 5 | "the step after is the need (`../room/card.md`)" | The step after is `../need/`, which reads `why/C_run/chain.json` | reasoning/need/helper/need.py:95; need/card.md:6 |
| 10-11 | "the next steps (the need, then the how)" | the need, then the direction | direction/card.md:3-6 |
| 104 | "Because it is long when the market falls (the side held: -331 points on 668 days)" | v8_run says "long when the market falls hard or falls ... the side loses 334.2 points on those 668 days" (the card's own table in line 138 says -334.2) | reasoning/why/v8_run/chain.md:5-6 |
| 140 | level 3 with "on which coins": "loss in those moves: signals -115.4, holding periods -90.4" | The output no longer has the loss over all costly moves by kind (removed 2026-12-16, card lines 91-93). It now gives the loss in the worst falls on coins moving on their own: signals -35.2, holding periods -14.8, trade gate +0.3 | reasoning/why/v8coins_run/chain.md:10-11 |

## need/card.md (1 untrue)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 6 | "the step after is the how" | The step after is the direction, which reads need.json; the how was replaced on 2026-12-16 | direction.py:100; how/card.md:3 |

## direction/card.md (2 untrue)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 6 | "after it: the research run (`run_brief`), then the judge" | The command it writes has no `--need C`. Without it, run_brief judges nothing ("no need: the ideas are not judged") | direction.py:112-115; orchestration/run_brief/helper/run_brief.py:175-176, 192-194 |
| 9-10, 24, 37-42 | "the requirements with their checks (the judge)"; rule 2 "Each requirement is checked by the need's metric on its part"; the "Checked by" column for signals and holding periods (the output also titles its table "Requirements (read by the judge)") | The judge (`check.py`) never reads direction.json; it reads need.json and chain.json. It checks one quantity: the idea's side points in the falls, total and per named coin group. The signal and holding-period requirements are checked by nothing, because the idea's record holds the position only | check.py:109-119, 154-156, 163-165; check/card.md:74; direction/v8coins_run/direction.md:7 |

## check/card.md (6 untrue)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 4-5 | "(`../README.md`, "Scope"): why → need → direction → (the research run) → the judge" | The README's Scope says "why → need → how → box → theme, then the judge" | reasoning/README.md:3-4 |
| 7-8 | "The old content of this folder (the night's provisional check ...) is replaced" | `check/v8_run/` still holds 4 files of the old check (keys "stronger (the judge)", "for the reason given (the need's gap)", "weights with it") | reasoning/check/v8_run/*.json |
| 20, 24, 52 | Input "a backtested idea whose effect step 5 confirmed ... its common record's daily file (`04_backtest/<run>/common/backtests/<id>/chart_bars.csv.gz`)"; rule 6 "Input: ideas step 5 confirmed" | Inside a run, every backtested idea is judged whatever steps 5 and 6 say (the card's own line 58 says so). The file read is the run record's chart file, `04_backtest/<run>/backtests/<rid>/chart_bars[.local].csv.gz`. `--chart` takes any chart; only `--register` limits the input to register books | orchestration/run_idea/helper/run_idea.py:287, 312-317; 04_backtest/helper/chart_files.py:41; check.py:137-145, 181-183 |
| 27 | Output: "`check/<campaign>_run/check.json` and `check.md`" | `--name N` writes N.json and N.md (v8coins_run also has register.* and longrun_research_records.*). `--out F` writes one idea's answer to F; inside a run that is `orchestration/run_idea/<run>/judge/<rid>.json` | check.py:184-192; check/helper/in_run.py:46-47 |
| 62-64 | "Tests: `helper/test_check.py`"; the list of functions | There is also `helper/test_in_run.py` (4 tests), and `in_run.py` is not in "Logic". check.py also has `register_keys`, `charts_of` and `judge_one` | ls; check.py:137-160 |
| 75 | "The falls outside are the portfolio's as it is today (v8 on its common records)" | The code reads the need's portfolio file (`need.json` "portfolio") and falls back to the live v8 file only when that path does not exist | check.py:77-81, 160, 169 |

## comparison/card.md (3 untrue)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 10-11, 81 | "One standard function answers it for every reading the reasoning layer asks"; "Used by: `read_test`, the cycle's report" | No step of today's chain calls a comparison spec. facts, why and check import compare.py's functions (`market_regime_prev`, `sources_of`, `falls_of`). Specs are used only by the earlier designs (cycle, diagnosis) | facts.py:208-224; why.py:29-34; check.py:77-89; cycle.py:28-32 |
| 112 | "(`runs/WORST_FALLS_RUN.md`)" | not on this branch (no such file in runs/) | ls runs/ |
| 124 | "50 tests pass" | 51 collected | test_compare.py |

## judge/card.md (5 untrue)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 15 | "A change file (`../README.md`, "A change")" | The README has no "A change" section; its JSON shapes are the comparison spec, the hypothesis and the reading. The shape is in judge.py's docstring and in common/change.md | reasoning/README.md:100-110; judge.py:1-10 |
| 21-22 | add: "`candidate` a strategy of the version's candidates (`orchestration/combine/portfolios/<v>/portfolio.json`, `candidates`)" | judge.py reads no candidates list. Any key with records on the portfolio's coins is joined; only "already held" is refused | judge.py:78-91, 168-171 |
| 54, 67, 69, 80 | "Used by: the reader, the cycle"; "Used by: the cycle, the operator"; "the cycle calls the judge many times"; "`<campaign>_run/H001.json` ... (written by the cycle)" | cycle.py calls no judge (its SCRIPTS are diagnosis, plan_test, comparison, read_test, challenge). Since R4 no step calls judge.py; `judge/second_20261210_run/` dates from before R4 | reasoning/cycle/helper/cycle.py:28-32 |
| 63 | "Used by: the reader, the challenge" | challenge reads a judge result only "for a campaign before R4" | reasoning/challenge/helper/challenge.py:58, 70 |
| 96-97 | "Choosing which change to judge is the plan step's (`../plan_test/`); reading the verdict, the read step's" | plan_test refuses a change or a replay (they are the operator's tools); read_test reads comparisons only | plan_test.py:25, 207; plan_test/card.md:3-6; read_test/card.md:3; README.md:16 |

## replay/card.md (3 untrue)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 4-5 | "frame built 2026-12-10 (`helper/replay.py`, 5 tests); the four parts are being built, one session each" | All four parts are built and their proofs are written with findings. test_replay.py has 7 tests, the part tests have 36 | reasoning/replay/helper/parts/; validation/{step5,admission,sizing,regime}.md |
| 63 | Done when: "the campaigns' hypotheses it serves replayed" | Since R4 no step plans a replay, so no current hypothesis is served by one | README.md:13-16; plan_test.py:25 |
| 66 | "Open: None yet." | The parts' proofs list open questions for the operator | replay/validation/admission.md:76; sizing.md:126 |

## information/card.md (1 untrue)
| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 41-49 | who uses the fields: "the diagnosis and plan_test steps", "plan_test, the components step" | The catalogue is read by `diagnosis/diagnose.py`, `plan_test/plan_test.py` and `hypotheses/hypothesize.py`, all earlier designs. No step of today's chain reads it, and the components step (`components/helper/*`) does not read `reasoning/information/` | diagnose.py:31; plan_test.py:28; hypothesize.py:40-41; grep |

The rest of information/card.md checks out: 136 csv files and 48 coins, `data_manager.py:1249`, the launcher line,
`venue_resolver.resolve`, `VENUE`, `idea_definition.md` line 8, and the CLI `--data` and `--out`.

## Earlier designs: does the card say it is replaced, and by what?
| folder | says so? |
|---|---|
| how | yes: "Replaced 2026-12-16 by `../direction/`" (how/card.md:3) |
| theme | yes: replaced by `../direction/` (theme/card.md:3) |
| box | yes: replaced by `../direction/` (box/card.md:3) |
| room | no. It still calls itself "the need" and only says the folder keeps the name `room/` until the clean-up (room/card.md:1-5); `need/card.md:5-6` is what says it is replaced |
| diagnosis | no. It says only "Reframed 2026-12-10"; `facts/card.md:3-4` says facts "will replace" it |
| hypotheses | no: nothing marks it replaced |
| rank | no: nothing marks it replaced |
| directions | no. It still calls itself "the reasoning layer's chain" and calls `cycle/` the old design |
| cycle | no. It says only "Reframed 2026-12-10"; README.md:35 and directions/card.md:5-6 call it earlier |
| plan_test | no. It says only "Reframed 2026-12-10"; README.md:35 calls it earlier |
| read_test | no, same as plan_test |
| challenge | no, same as plan_test |

## Found, not documentation (faults in rules or code; not fixed)
1. **A direction's run is not judged.** `direction/v8coins_run/command.md` (from direction.py:112-115) launches
   `run_brief` without `--need v8coins`, so in_run never records a need and no idea of that run is judged
   (run_brief.py:192-194).
2. **Current steps depend on folders marked for the clean-up.** facts imports `room/helper/room.py`'s
   `observations` (facts.py:24, 211), and decisions.py adds `room/helper` to sys.path. The need's unit tests exist only in
   `how/helper/test_need_how_box_theme.py`, which is in a folder marked "kept until the clean-up list". Removing room/
   or how/ as the cards say would break facts and drop the need's tests.
3. **The judge can silently use the wrong portfolio for its outside falls.** `check.outside_falls` falls back to the
   live v8 file when the need's portfolio path does not exist from the working directory (check.py:80). need.json
   stores the path exactly as given: relative `runs/reasoning_layer_v2_test/portfolios/v14_24coins.json` for
   v14/v21/v24, `../../trading-bot/...` for v8, absolute `/home/user/...` for v8coins. Run from the repo root, a check
   on v14/v21/v24 would read v8's falls outside 2016-2021 and say nothing.
4. **No helper reads facts' outputs**, and none checks a direction's per-part requirements (signals, holding periods
   "at least 0"). The why and the judge do not use them.
5. Out of scope but seen: `replay/validation/admission.md`, `box_change_e1.md` and `box_change_e2.md` name
   `../helper/test_admission.py`, which does not exist (the file is `test_part_admission.py`).
6. Two things are called "the judge": `check/card.md` titles itself "the judge" and in_run's note says "THE REASONING
   LAYER'S JUDGE", while `judge/` is the change judge of 2026-12-10. README.md:46 still lists `judge/` as notion C with
   no word on `check/`.

Not determined: whether the operator approved `check/card.md` ("for the operator's approval") and `judge/card.md`
("for the operator's review"). No record of either approval was found; I do not know.

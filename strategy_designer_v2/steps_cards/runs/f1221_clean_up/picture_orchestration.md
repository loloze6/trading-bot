# Audit: orchestration cards, distinct_bets, components, against the code (2026-12-21)

Read-only. Branch `f1221-clean-up`, head `0463b190fbd`. Paths are from `strategy_designer_v2/steps_cards/`. "Line" = the
card's line today. Each row: a sentence not true of the code and files today, what is true, the evidence. Then what the
code does that the card does not say. Then faults found in rules or code (not documentation; not fixed).

Method: each card read in full; each helper's argparse, functions and writes read; backticked paths checked on disk
(script); tests counted with `pytest --collect-only -q` on the scratch folder venv; `select_next.records()`,
`wishes.open_wishes`, `update.candidates` run read-only. No backtest, no model call, no `--help` needed (argparse read).

## Counts

| Card | Not true today | Missing from the card |
|---|---|---|
| orchestration/run_brief/card.md | 7 | 5 |
| orchestration/run_idea/card.md | 6 | 4 |
| orchestration/select_next/card.md | 6 | 3 |
| orchestration/loop/card.md | 7 | 2 |
| orchestration/combine/card.md | 17 | 3 |
| orchestration/portfolio_rule_judge/card.md | 5 | 2 |
| common/distinct_bets.md | 6 | 2 |
| components/card.md | 7 | 2 |
| components/INDEX.md | 4 | 0 |

## The audit of 2026-12-17 (`night20261218-clean-up:.../picture_orchestration.md`), its rows re-checked

| Card | Old row | Today |
|---|---|---|
| run_brief | 81-83 how to call (no `--need`, direction parts) | still true (card 81-84) |
| run_brief | 102-105 `auto` rule | still true |
| run_brief | 105-106 `target_box.json` content | still true |
| run_brief | 116 refusals | still true |
| run_brief | missing: kinds; `--need` checks; "already indexed"; | still missing |
| run_brief | missing: "no run has served a need yet" | **fixed by the merges**: `v8coins_direction_run` is on the working branch: `orchestration/loop/v8coins_direction_run/need.json`, 36 answers in `orchestration/run_idea/v8coins_direction_run/judge/` |
| run_idea | 45-47 portfolio update timing | still true (now 45-48) |
| run_idea | 61-101 fields (Judge, common_record) | still true (now 65-105; `retest` added since) |
| run_idea | 119-141 storage | still true (now 123-145; `superseded/` added since) |
| run_idea | 151 `--python` | still true (now 155) |
| run_idea | missing: step 9 call, failures, judge's readers, judge not called again | all still missing |
| select_next | 40-41 order | still true (now 41-42) |
| select_next | 113-116 topic 46 | still true (now 141-144) |
| select_next | 143-154 today's records | still true (now 171-182); numbers below |
| select_next | 173 pinned sentence | still true (now 201) |
| select_next | missing: `excluded`; what it prints | still missing |
| loop | 14, 19 starting idea | still true |
| loop | 33-34 one score | still true |
| loop | 46 goal in the table | still true |
| loop | 61 discovery ideas in group 1 | **fixed**: card 61-62 now says follow-ups, after the run's subject |
| loop | 127-131 storage (`need.json`) | still true (now 133-137), plus `corrections.json` |
| loop | missing: queue.json fields; loop.jsonl kinds | still missing |
| combine | 1 "not built" | still true |
| combine | 63 update called "right after" | still true (now 82) |
| combine | 211 "(when built)" | still true (now 230) |
| combine | 213-215 how to call | still true (now 232-237), more since (below) |
| combine | 230-231 status 2026-11-26 | still true (now 249-250) |
| combine | missing: `judge_unseen.py`; test_boxes/test_sizing | still missing |
| components | 11 broken path | still true |
| components | 74 index-line format | still true (now 96) |
| components | 105 `--list` | partly fixed: line 122 shows `--list` without `--python`; line 127 still says "open wishes" only |
| components/INDEX | lines 10, 11, 15 name classes not in the file | still true |
| found 1 | the judge never runs in a conductor run | still true (`research_loop/helper/conductor.py:261-262`, no `--need`) |
| found 2 | run_brief's text says 8 coins; usage omits `--need` | still true (`run_brief.py:3-5,140,170`) |
| found 3 | `loop.jsonl`'s "why" shows the score, not the group or priority | still true (`loop.py:323`) |
| found 5 | `held.json` frozen at topic 44's 20 books | still true, and wider now (below, select_next 81) |
| found 7 | broken path in `components/card.md:11` | still true |
| found 8 | pinned sentence on helpers with no `--python` | still true (select_next 201, combine 239) |

---

## orchestration/run_brief/card.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 37 | "'Not researchable' ends the call: no brief, no run" | It prints the reason and exits 0; the run's `data_use.json`, `need.json` and `target_box.json` are already written (they come before step 1). Step 1's "already indexed" answer also ends the call | `run_brief.py:189-206,109-112` |
| 63, 74 | logs: "`orchestration/run_brief/<run>/logs/<brief>/<step>.txt`" | Step 1's log is in `logs/step1_<first 40 characters of the theme or source>/step1_brief.txt`, not under the brief; step 2's under `logs/<brief>/`. The logs are ignored by git (root `.gitignore:24` `logs/`): only on the machine that ran | `run_brief.py:96-97,130`; `run_brief/v8coins_direction_run/journal.jsonl` line 1 |
| 81-84 | how to call: `... [--data-use 2] [--target-box auto \| --target-box "falling calm, long"]` | Also `--need CAMPAIGN` (only at line 129); `--target-box` takes a direction, parts separated by `;`: `auto`, `auto box`, `auto kinds`, a box, `source: ...`, `horizon: ...`, `lacking information: ...`, `lacking source: ...` | `run_brief.py:171-176`; `common/target_box.py:548-586` |
| 102-104 | "`auto` applies the rule (share of market days ... / (1 + strategies ...))" | `auto` first reads the last version's analysis (`portfolio_analysis/<v>/direction.json`) and takes the first box of the direction's ranking with ranked > 0 (money left / (1 + failed tries)), and the kinds; the market-share rule only when that version has no analysis | `common/target_box.py:614-630` |
| 105-106 | "writes `target_box.json` once: the regime, the side, who chose it, and ... its table of the twelve boxes" | Also `kinds`, `kinds_from`, `lacking`, `lacking_from`, `need_from`, `failed_from` or `box_from`, `at`; with `auto` and no box ranked above 0, `regime` and `side` are null | `common/target_box.py:619-644` |
| 115-116 | "Refused before any call: ... a target box that is not `auto` or one of the twelve boxes" | Refused when the value is not a direction (any part above); also refused: a `--source` file that does not exist; `--need` with no `reasoning/need/<C>_run/need.json`, or a run already serving another campaign | `common/target_box.py:595-600`; `run_brief.py:184-185`; `reasoning/check/helper/in_run.py:34-39` |
| 129 | `--need`: "Written once ..., kept when resumed" | Rewritten at every call that names the same campaign, with the need's sentence read again from `reasoning/need/<C>_run/need.json` (kept only when the call omits `--need`) | `in_run.py:30-43` |

Missing from the card:
- Kinds of idea from `--target-box` (`source:`, `horizon:`, `auto kinds`): printed at start, then `run_idea` writes `in_kinds` in each row (`run_brief.py:198-200`; `run_idea.py:292-294`).
- The order of the start: data use, then the need, then the target box, then step 1 (`run_brief.py:189-203`).
- What it prints (the run's coins, "serves the need of C" or "no need: the ideas are not judged", the box, the kinds) (`run_brief.py:191-200`).
- A run that served a need exists: `v8coins_direction_run` (`orchestration/loop/v8coins_direction_run/need.json`, 36 judge answers).
- The helper's own docstring and `--data-use` help still say 8 research coins; the card says 12 (true: `common/coins.py:38`) (`run_brief.py:140,170`).

## orchestration/run_idea/card.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 31-32 | similarity register: "after the chart files" | After the chart files, the judge and, in a data-use-2 run, step 9's common record | `run_idea.py:331-361` |
| 45-48 | portfolio update "right after a candidate's common record ...: a new portfolio version when the list of candidates changed" | Called at the very end, after step 7 and the unseen test, whenever the candidate's common record exists (a resumed call too); `update.py` builds when the list, the rules in force or a candidate's record sha256 change | `run_idea.py:401-405`; `combine/helper/update.py:363-385` |
| 52-53 | "A step 7 line, the chart files or the similarity check that fail are recorded ... and the run goes on" | The judge, the common record, the unseen test and the portfolio update are not `required` either | `run_idea.py:338,352,398,405` |
| 65-105 | "The fields of a run's row": 1 to 5c | Also: `judge` (a column of `table.md`), `common_record`, `retest` ("corrected data"), `backtest`, `cost`, `consumption` (in `table.json`) | `run_idea.py:212,246-247,276,306,340,354` |
| 123-145 | Storage | Missing: `orchestration/run_idea/<run>/judge/<rid>.json`; the set-aside files `04_backtest\|05_verification\|06_profitability/<run>/superseded/<rid>__<sha>/` and `orchestration/run_idea/<run>/superseded/` (the judge's); step 9's `orchestration/common_record/<run>/<rid>.json` and `04_backtest/<run>/common/backtests/<rid>/`; logs are not in git (`.gitignore:24`) | `in_run.py:46-47`; `run_idea.py:47-58,349-353` |
| 155 | "`--python`: ... (steps 4, 5 and 7 run code on the record with it)" | Also given to step 9's common record and the unseen test | `run_idea.py:352,398` |

Missing from the card:
- Step 9's call: in a data-use-2 run, a confirmed and profitable-enough idea gets `common_record.py PLAN --run --python` after the judge; journal line `common_record`; row field `common_record` (`run_idea.py:346-354`).
- The judge is not called again when its answer exists (`done=jf.exists()`, `run_idea.py:339`); a retest sets its answer aside so it is judged again (`run_idea.py:52`).
- The judge's readers: line 7.d gets the answer when the idea reduces the cause (`in_run.note`, `in_run.py:77-88`), `select_next` group 1.5 (`select_next.py:249-250`).
- A retest redoes steps 4 to 6 and the judge, not step 9's common record (its file exists, `run_idea.py:353`).

## orchestration/select_next/card.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 41-42 | "a brief's own ideas first ... then every other candidate, by the score" | Then group 1.5 (a run with a need), group 2 (w > 0.5), group 3, each by priority = score x w; the run's subject before every discovery idea | `select_next.py:240-250,269-270` |
| 80-81 | w: the nearest **held** book: "a paying book or one of the portfolio's" | "The portfolio's" is `register/held.json`: topic 44's 20 books of 2026-11-24. Today's portfolio v27 has 37 strategies, 3 of them in `held.json`; 19 are confirmed Calmar-only books (kind `confirmed`), so 17 of v27's books count as held for nobody | `register/held.json` (`made_utc` 2026-11-24, 20 keys); `combine/portfolios/v27/portfolio.json` |
| 128-129 | "a discovery's record is 0.157 today (20 of 132), below step 2's 0.239, 7.b's 0.225 and 7.d's 0.285" | 2026-12-21: 0.166 (23 of 143); step 2 0.228, 7.b 0.219, 7.d 0.280: still below all three | `select_next.records()` |
| 141-144 | "Until topic 46 shortens the ids" | Topic 46 built 2026-11-23; the length check stays | `topics/46_*.md:3`; `select_next.py:159-169` |
| 171-182 | "Today's records (every named run, 2026-11-16 ...)" | 2026-12-21: 7.e 93 of 120, 0.770; 7.d 77 of 277, 0.280; step 2 32 of 143, 0.228; 7.b 97 of 445, 0.219; 7.g discovery 23 of 143, 0.166; 7.g 28 of 222, 0.129; 7.a 0 of 9, 0.091; 7.c 1 of 33, 0.057 | `select_next.records()` |
| 201 | "started with another Python and `--python VENV_PYTHON`, it starts again on the venv" | `select_next.py` has no `--python` (argparse: `--run`, `--top`); started otherwise it refuses | `select_next.py:309-313`; `common/pinned.py:47-65` |

Missing from the card:
- Statuses `excluded` (the ideas `loop` passes: its failed ones; `run_idea` for 7.g's call) and `not testable: its id is too long ...` as printed (`select_next.py:253-260`).
- What it prints: a records line, then `Rank, Idea, Line, Generation, Record, Score, Group, Parent's difference, Priority, Status`; `--top` default 20 (`select_next.py:312-322`).
- Group 1.5 is not treated as "a brief's own idea" by 7.g's call rule (only group 1 blocks the line) (`select_next.py:302`).

## orchestration/loop/card.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 9, 14, 19 | "from one starting idea"; "Input: a starting idea ... with its brief"; "the first on the starting idea" | Optional: without it the loop takes the ideas already written in the run (how `run_brief` calls it; line 147 says so) | `loop.py:255,266-267` |
| 33-34 | "ranked by one score (the record ... / (1 + its generation))" | Ranked by the run's subject, then group, then priority = score x w | `select_next.py:269-270` |
| 46 | "marked in the queue and the table ('goal reached')" | Only in the queue (`GOAL REACHED`); `run_idea`'s table has no such mark | `loop.py:124-137`; `run_idea.py:211-225` |
| 85-86 | taken ideas: "`select_next` then ranks them ... by its one score, unchanged" | By group and priority, as every idea | `select_next.py:240-270` |
| 120-122 | queue: "its line, generation, record, score, rank ... (... excluded: its call failed)" | `queue.json` holds `idea, line, generation, record, score, status` (no group, priority, w); statuses also "not testable: its id is too long ..." | `loop.py:138`; `select_next.py:259-260` |
| 123-124 | turns: "one line per turn ...; one line per call of the components step ...; one line per discovery" | Also `stop` lines, `failed:` and "not run: the model service refused" outcome lines, `resumed`, `taken`, `corrections` lines; a turn's `why` shows the score formula, not the group or priority that decided it | `loop.py:183,222,247-248,272,282,289,292,298,312,318,323` |
| 133-137 | Storage `<name>_run/`: queue, loop.jsonl, data_use.json, target_box.json | Also `need.json` (`run_brief --need`) and `corrections.json` (written at each start when found, `common/corrections.py`) | `in_run.py:18-19`; `corrections.py:4,112-122` |

Missing from the card:
- At every start the loop runs the corrected-data check before anything else, also in a run with nothing to correct (it writes the file only when an idea is found or an old file exists) (`loop.py:270-273`; `corrections.py:112-122`).
- Its docstring still says a discovery's ideas "are first ideas, ranked like any brief's" (`loop.py:11`), against `select_next` and this card.

## orchestration/combine/card.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 1 | "(designed 2026-11-25; not built)" | Built: v1 to v27 and three named versions (`a1218_today`, `a1218_distinct_bets`, `a1218_distinct_bets_full`) | `combine/portfolios/` |
| 44-46 | "rules 2 and 4 in `choose`; rule 5 in `rule5`" | True of brief_order. Under the set in force: admission widened by `calmar_only`, rule 4 by `same_bet_graph` + `largest_set`, weights by `erc_weights` (`choose` computes `rule5` then replaces it) | `combine.py:89-100,103-143,159-162,193-258` |
| 58 | "'brief_order', which still rebuilds v24 exactly" | Not verified here (needs a rebuild); no test pins the v24 rebuild (`test_update.py` names none) | `helper/test_update.py` test list |
| 68-69 | "asked by name (`update.py --rules distinct_bets --name NAME`) ... its `portfolio.json` says `rule_set`" | distinct_bets is the set in force; the other set is `--rules brief_order --name NAME`. `rule_set` is written for every set but brief_order: v25 to v27 carry `distinct_bets`; a brief_order version by name carries none (`a1218_today`) | `update.py:346,411-425`; `portfolios/a1218_today/portfolio.json`, `portfolios/v25/portfolio.json` |
| 82 | step 10: "built by rules 1 to 5 above"; "called by `run_idea` right after a candidate's common record" | Built by the set in force, distinct_bets (Calmar-only admission, largest set, equal risk), not the table (brief_order); called at the end of `run_idea` (after step 7 and the unseen test) | `update.py:67-69,363-385`; `run_idea.py:401-405` |
| 83 | step 11's output: "`measures.json` ..., the INDEX line" | Each new version also gets its honest figure (the portfolio rule judge on its own rules, books made before it): `honest.json`, `honest.daily.csv.gz`, `honest.held.json.gz`, `measures.json` `figures`, the INDEX column "Honest: 2018-2026"; then its analysis | `update.py:246-281,436-447`; `portfolios/v27/` |
| 86-88 | "A candidate: a register book of kind `paying` ... with a common record" | Under the set in force, also a `confirmed` book whose step 6 failed on the Calmar alone: 290 candidates today, 160 of them paying | `update.py:94-98`; `combine.py:193-199`; `update.candidates` run |
| 91-93 | "`RULES` in `helper/update.py`: one line per rule of the table above" | `RULES = RULE_SETS[IN_FORCE]`: distinct_bets's text; the table is brief_order's (`RULES_BRIEF_ORDER`) | `update.py:53-69` |
| 174 | addition: "built twice by rules 1 to 5 ... as step 10 builds it" | `addition.py` builds both by brief_order (paying candidates only, brief order, rule 5), not by the set in force | `addition.py:68,74`; `update.py:94-98,323-333`; `combine.py:190,212` |
| 211-213 | Input: "... the unseen coins' results (1u)" | Read only by `judge_unseen.py` (versions v1, v2, v2b, line 121); steps 10 to 12 read none | `judge_unseen.py`; `update.py` |
| 216-228 | Output | Missing: `honest.json` and its two files, `figures` in `measures.json`, `rule_set`, versions named by `--rules` (not in the v sequence; their INDEX lines in the same table) | `update.py:246-281,344-347`; `portfolios/INDEX.md:44-46` |
| 230 | "## How to call it (when built)" | Built | as line 1 |
| 232 | `boxes.py` (no option) | Takes `--kind` (default paying) and `--out` | `boxes.py:133-134` |
| 234 | `update.py`: "a version if the list changed" | When the list, the rules or a record changes; also `--rules NAME --name NAME` and `--honest VERSION ...` | `update.py:363-385,410-413` |
| 237 | `final_test.py VERSION --python VENV_PYTHON` | `VERSION [VERSION ...] --python VENV_PYTHON [--expected FILE] [--resume]`; several versions need `--expected` | `final_test.py:366-375` |
| 239 | "started with another Python and `--python VENV_PYTHON`, it starts again" | Only `final_test.py` takes `--python`; `boxes`, `combine`, `update`, `addition`, `sizing`, `judge_unseen` refuse unless started with the venv | argparse of each helper; `common/pinned.py:47-65` |
| 249-250 | "status 2026-11-26: ... no common record exists yet, and no final test has been made" | 291 register books have a common record; two final tests: `final_XLM-SOL-DASH-UNI-LINK-FET-SHIB` (v8, "go" 2026-12-03) and `final_ICP-CVX-QNT-MANA` (`a1218_today` and `a1218_distinct_bets`, done, decision empty) | `combine/final_tests/*.json` |

Missing from the card:
- `judge_unseen.py --version NAME` and `sizing.py VERSION [--coins] [--accepted-fall] [--write]` in "How to call it" (`judge_unseen.py:51`; `sizing.py:111-114`).
- `test_boxes.py` (5 tests) and `test_sizing.py` (3) beside `test_update.py` (31) and `test_addition.py` (2); "Done when" names only the last two.
- `reasoning/judge/helper/judge.py` (named at line 46) re-weights an added or removed strategy by brief_order's `rule5`, not by the set in force (`judge.py:34-41,174-176`).

## orchestration/portfolio_rule_judge/card.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 4 | "called by `../combine/helper/update.py --honest`" | Also called by `update.py` after every new version (step 10), so by `run_idea` and `night_merge` through it, with `--made-before` the version's `made_utc` | `update.py:256-258,436-443` |
| 19-27 | rules by name, parts | The judge's names: brief_order is `today` (also `today_sign`, `today_in_sample`), 11 named rules; combine calls the same rules `brief_order`; `update.judge_rule_of` maps a version's rules to a name | `judge_rule.py:47-59`; `update.py:232-243` |
| 31-33, 72 | options `--draws`, `--against`, `--made-before`, `--out` | Also `--workers` (default 3) and `--without-run RUN` (repeatable: leaves a run's books out; recorded as `without_runs`) | `judge_rule.py:406-419` |
| 62 | "Books without a research chart (62 of 259 on 2026-12-18)" | 62 of 291 books with a common record, 2026-12-21 | `up.has_common_record`, `bx.research_record` run |
| 92 | "every version's measures carry its honest figure beside the in-sample one" | v8 to v27 and the three named versions do; v3 to v7 carry "not judged" (rules not recorded); v1, v2, v2b carry no `figures` | each `portfolios/<v>/measures.json` |

Missing from the card:
- The judge's docstring names a function `versions_honest` that does not exist (it is `update.judge_rule_of`) (`judge_rule.py:47`).
- Its output also records `made_before` and `without_runs` (`judge_rule.py:417-419`).

## common/distinct_bets.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 17 | "beat today's rules (which keep whichever version of a bet was found first)" | "Today's rules" are brief_order, no longer in force since 2026-12-20 | `update.py:68` |
| 47, 87-89 | "all 202 strategies admitted today"; "Today's 202 admitted strategies: 34 held ...; today's rules (brief order) hold 18" | Dated 2026-12-18; v27 (in force): 290 candidates, 37 held | `portfolios/v27/portfolio.json` |
| 64-66 | "'Admitted' is the portfolio's rule 2 in force (today: ... step 6 profitable enough ...; the new rule: the same without step 6's Calmar check)" | Rule 2 in force is distinct_bets's: paying, or step 5 confirmed with step 6 failed on the Calmar alone (the other step 6 checks still asked) | `update.py:63`; `combine.py:193-199` |
| 90 | "*Today's rule 4 against this definition:* brief order ..." | brief_order's rule 4; the rule 4 in force is the largest set | `update.py:64-68` |
| 116 | "*Today's rule 5 against this definition:* rule 5 shares money by crowding" | brief_order's; the weights in force are equal risk | as above |
| 5, 8 | `runs/NIGHT_20261218_PORTFOLIO_RULE_RUN.md`, `runs/night_20261218/...` | From `common/` the paths are `../runs/...` (the files exist under `steps_cards/runs/`) | path check |

Missing from the card:
- The largest set has a 15-minute limit; a set not solved to optimality is said in the version's `left_out` (`combine.py:103,228-229`).
- The held strategies are listed in brief order (`made_utc`, then key), though the set does not depend on it (`combine.py:225-236`).

## components/card.md

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 11 | "(Sections adapted from `../../HOW_WE_DESIGN_A_CARD.md` ...)" | From `components/` the file is `../HOW_WE_DESIGN_A_CARD.md` | path check |
| 96 | index line: "`built: <class> (<settings>)` \| `exists: <class> (<settings>)`" | Written `built: <Class> {json settings}` (no line uses parentheses) | `components/INDEX.md`; `build_component.py:376-382` |
| 98 | "Used by: `select_next` ..., the operator" | Also `run_idea` (`wishes.unblocked`: step 3 again) and `loop` (`open_wishes`: when to call the step) | `run_idea.py:281`; `loop.py:83` |
| 101 | "**Still open** = the wishes ... with no line in the index" | Also a wish whose last line is a limit of the data at another data version (the card's own line 78) | `wishes.py:63-79` |
| 127 | "`--list`: prints the open wishes of those runs (run, plan id, wish name)" | Prints the open wishes, the answered ones with their answer, and the count | `build_component.py:402-409` |
| 189 | "`builds/<class>/` per component built" | Also `builds/not_built/<run>/<plan>/<wish>/answer.md` for every build tried and undone | `build_component.py:16-17,388-391` |
| 239 | "Tests: this step's 6" (proof of 2026-11-17) | 16 tests today (a dated proof) | `pytest --collect-only components/helper/test_components.py` |

Missing from the card:
- `--model` defaults to `claude-opus-5-5` (`build_component.py:396`).
- A wish whose name holds " \| " is never read as answered (fault below).

## components/INDEX.md

A record: each line was true when written. Not true of the code today:

| line | the sentence (short quote) | what is true today | evidence |
|---|---|---|---|
| 10 | `... \| LowerWickShareComponent \| built: LowerWickShareComponent {}` | No such class in `trading-bot/strategies/strategy_components.py` | `grep '^class '` (208 classes) |
| 11 | `... \| LowerWickComponent \| built: LowerWickPercentComponent {}` | No such class (merged into `LowerWickComponent`, card line 43-44) | as above |
| 15 | `... \| ConvexHighProximityComponent \| built: ConvexHighProximityComponent {...}` | No such class (line 22: built as `HighProximityMomentumComponent`) | as above |
| 253 | `night10_fallcalmlong_run \| 089-03_... \| DownDayVolumeFadeRatio (...) \| measures \| exists: DownBarVolumeFadeComponent {...}` | Read by code as the wish "DownDayVolumeFadeRatio (...)" with the answer "measures \| exists: ...": the wish stays open and the plan blocked | `wishes.py:42-55`; `wishes.open_wishes(['night10_fallcalmlong_run'])` = 1 |

(368 lines: 366 records, 287 built, 71 exists (one of them line 253), 8 cannot build; no line yet carries a data version.)

---

## Found, not documentation (faults in rules or code; not fixed)

1. **"What a run adds" measures a portfolio that is not the one in force.** `addition.py` calls `up.candidates(books)` and
   `up.select(...)` without `parts`, so both portfolios are built by brief_order (160 paying candidates, brief order,
   rule 5), while step 10 builds by distinct_bets (290 candidates, largest set, equal risk)
   (`addition.py:68,74`; `update.py:94-98,323-333`; `combine.py:190,212`).
2. **The live book's judge re-weights by the old rule 5.** `reasoning/judge/helper/judge.py` adds or removes a strategy
   and computes the weights with `combine.rule5`, and checks the file's weights against it (`rule5_check`); a
   distinct_bets version's weights are equal-risk, so the check fails and the new weights are not the rules in force
   (`judge.py:34-41,174-176`).
3. **A wish whose name holds " | " is never answered.** `wishes.answers` splits an index line on " | " (3 splits);
   `wish_name` keeps everything before the first colon, so a wish line `Component: X (...) | measures: ...` gets a name
   with " | " in it. Its index line (INDEX.md:253) is read back as another wish with the answer "measures | exists:
   ...": `night10_fallcalmlong_run` keeps 1 open wish for ever (asked again on each components call of that run), and
   plan 089-03 is never unblocked (`wishes.py:21-23,42-55`).
4. **`select_next`'s held books are frozen** at topic 44's 20 books (`register/held.json`, 2026-11-24): of v27's 37
   strategies 3 are in it; its 19 Calmar-only books (kind `confirmed`) are not "held" at all, so follow-ups of ideas
   that copy them are not put back (w stays high).
5. **The judge still never runs in a conductor run**: the session prompt starts `run_brief` without `--need`
   (`research_loop/helper/conductor.py:261-262`); only `v8coins_direction_run` (started by hand) was judged.
6. **`loop.jsonl`'s "why" does not show what decided the pick** (group, subject, priority): it logs score = record /
   (1 + generation) (`loop.py:323`).
7. **Stale code text**: `run_brief.py:140,170` (8 coins), `run_brief.py:3-5` (no `--need`); `loop.py:11` (discovery
   ideas "ranked like any brief's"); `update.py:1-3` (rules 1 to 5); `combine.py:1-8` (rules 1 to 6, unseen coins);
   `judge_rule.py:47` (`versions_honest`).
8. **A retest leaves step 9's common record as it was** (`run_idea.py:353`, `done` when the file exists); whether a common
   record can read corrected rows was not checked here.
9. **The pinned sentence** copied into every card is wrong for helpers with no `--python` (select_next 201, combine 239);
   `pinned.ensure` would re-exec with `--python` passed through and argparse would refuse it.
10. **`rule_set` is missing on brief_order versions**: a version built by name with brief_order has no `rule_set`
    (`update.py:346`), so it is told apart only by its `rules` text (`update.judge_rule_of` does this).

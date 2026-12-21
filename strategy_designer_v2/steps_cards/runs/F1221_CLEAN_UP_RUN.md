# 2026-12-21: the clean-up redone on today's working branch (line E36)

## State (updated at each stage)
2026-12-21 04:23 UTC. Branch `f1221-clean-up` from `origin/ccr-6624e33e-aakrpv` at `0463b190fbd` (= master
`15e3bdc3355` + the NEXT_STEPS of 2026-12-21). Done and pushed: the earlier clean-up's commits carried over (below).
Running: the re-check of the cards corrected on 2026-12-18 against today's code. Next: the corrections of part 2 (the
cards the night's branches changed), each kind its own commit; the tests after; an independent review; one message to
the designer.

## The need and the ask
The night's need: **make the live trading (the portfolio and its coins) stronger: a higher yearly return at the
accepted worst fall, on years not used to choose.** This session's: the repository says only what is true today, one
place per thing, one layout. The ask (the designer for the operator, 2026-12-21, "E36 go"): redo the clean-up of
`night20261218-clean-up` (`NIGHT_20261218_CLEAN_UP_RUN.md`) on today's state; then the cards the night's branches
changed (run_brief, run_idea, select_next, loop, combine, components, steps 01-03, data_available, live_preparation,
common/data/); not touched: CLAUDE.md, HOW_WE_DESIGN_A_CARD.md (the earlier proposal stays a proposal), the renames
c2-c5 (listed as a proposal), `trading-bot/` code.

## Expected outcomes (before)
| Outcome | Reading |
|---|---|
| (a) the earlier commits carried over, the new cards made true, the tests as before, the review's errors fixed | to the designer's review, then merge |
| (b) part of it: what blocked named | |

## The list (what changes, by kind, counts)
| Kind | What | Count | Source |
|---|---|---|---|
| carried over | c1 (the need's tests beside the need; `observations` into facts), (a) the documents of 2026-12-18, b1 (the 12 replaced reasoning folders' code and cards; records kept), b2 (common code only they read), b3 (`runs.html` untracked), e1 (the backtest topic, now **80**: 76 is taken), (a fix) | 7 commits | `night20261218-clean-up` |
| dropped from it | the CLAUDE.md and HOW_WE_DESIGN proposal (`cde30f4e5f9`, `90c4e3bca3d`): not touched by this ask; **and its sentence "nothing here trades live yet" is wrong today**: live since 2026-12-09 (`live_preparation/06_live.md`; the service passes `$ORDERS`) | 2 commits | |
| conflicts resolved | `common/README.md` (rows of both), `orchestration/README.md` (`portfolio_rule_judge` kept), `topics/NEXT_STEPS.md` (the designer's text kept where both changed a line; T71 and A37 brought to today) | 3 files | |
| (a2) cards the night's branches changed | orchestration: run_brief 7 + 5 missing, run_idea 6 + 4, select_next 6 + 3, loop 7 + 2, combine 17 + 3 (it still describes brief_order as the rules in force), portfolio_rule_judge 5 + 2, distinct_bets 6 + 2, components card 7 + 2, components INDEX 4 | 65 + 23 | `f1221_clean_up/picture_orchestration.md` |
| (a2) | steps 01 6, 02 9, 03 7; common: data_available 5 (19 coins; 66 today), data_card 2, data/*.md 4, data_map 13, extra_series 10 (D1, D3, D4, D7 open: all fixed), run_coins 4, coins 6, README 9 | 75 | `f1221_clean_up/picture_steps_data.md` |
| (a2) | live_preparation: README 18 (status rows and index), 06_live 14, 04_hosting 11, 02_bot_portfolio 11, 03_operations 10, 03_live_mode 7 (still "no real order"), 03_bot_parameters 7, 00_plan 3 (still "nothing trades"), 21 other cards 52 | 133 | `f1221_clean_up/picture_live.md` |
| (a3) re-check of the cards corrected on 2026-12-18, against the code changed since | information 8, data_use 8, common_record 5, 04_backtest 3, the change judge 3, forward_record 3, orchestration README 3, 14 others 1 or 2 | 44 + 13 | `f1221_clean_up/picture_recheck.md` |
| proposed, not done | c2 (three judges: `reasoning/check`, `reasoning/judge`, `orchestration/portfolio_rule_judge`: the words), c3 (helper names: `conductor.py`, `analyse_portfolio.py`, `compare.py`, `catalogue.py`), c4 (record names: 12 `BUILD_<X>.md`, 6 without `_RUN`, 1 lower case), c5 (`topics/57_review/`'s 1,081 files of 22 records to `runs/`; `08_review/` to topic 44); CLAUDE.md's live sentence | | |

## The commits (each its own kind, approvable apart)
| Commit | Kind | What | Proof |
|---|---|---|---|
| `75731ca4ac3` | c1 | the need's tests beside the need; `observations` moved into facts | facts on v8, code before and after, today: 3 files byte-identical |
| `bf76226ef05` | a | the documents of 2026-12-18 (conflicts in 3 files resolved) | words only |
| `c7868b114bb` | b1 | the 12 replaced reasoning folders' code and cards removed; their records kept | the tests below |
| `bae2481afdf` | b2 | common code only they read | the tests below |
| `108b0939586` | b3 | `run_viewer/runs.html` untracked (its card's rule: committed on the run-visualizer branch only) | |
| `fcfd7ad9fad` | e1 | topic 82, first numbered 80 (the backtest's files: 1,788,777 of 1,856,920) | |
| `33fdd83ad24` | a fix | the 2026-12-18 review's 10 errors | |
| `9329f6bff5a` | record | this record, the reviewers' tables, the night's record carried over | |
| `be5cdf400d0` | a2 | orchestration: run_brief, run_idea, select_next, loop, combine, portfolio_rule_judge, distinct_bets, components (61 sentences + Open lines) | words only |
| `257e91a79f9` | a2 | live_preparation: 27 files, about 115 sentences | words only |
| `0daa96a7d5e` | a2 | steps 01-03 and the data cards, coins, run_coins, common/README (about 70) | `data_available.md`'s two tables and capital words checked unchanged |
| `97ed44ca072` | a3 | 19 cards of 2026-12-18 brought to today's code (about 55) | the tables code reads (direction.md, information card) checked unchanged |
| `cd9f1337fa7` | a fix | the independent review's 8 errors (`f1221_clean_up/review_of_the_documentation.md`) | |
**Tests** (`pytest -n 2`, the pinned venv): base `0463b190fbd` **685 passed** (685 collected; 27 min 56 s); after
`97ed44ca072` **563 passed, 0 failed** (26 min 59 s) = 685 − 122 (the replaced folders' tests 120 + `test_portfolio_gap` 2;
the need's 5 moved, kept). The edits after it are 10 words in 10 cards. **Commands**: `run_idea`, `loop`, `run_brief`
`--help` (with `--python`), `select_next`, facts, why, need, direction, check, `judge_rule` `--help` (with the venv): all run.
**Left on purpose:** sentences of cards a model call pastes (`backtest_record.md`, `idea_category.md`, the fold lists of
`data_available.md`); CLAUDE.md and HOW_WE_DESIGN (the earlier proposal stays on `night20261218-clean-up`; its
"nothing trades live yet" is wrong today: live since 2026-12-09, `06_live.md`).

## Found, not touched (faults in rules or code; for the designer and the operator)
| # | What | Evidence |
|---|---|---|
| g1 | **"What a run adds" (`combine/helper/addition.py`) builds both portfolios by brief_order** (160 paying candidates, rule 5), while the version in force is built by distinct_bets (290 candidates, largest set, equal risk) | `addition.py:68,74`; `update.py:94-98,323-333` |
| g2 | **The change judge (`reasoning/judge/helper/judge.py`) re-weights by the old rule 5**; a distinct_bets version's equal-risk weights fail its `rule5_check` | `judge.py:34-41,174-176` |
| g3 | a wish whose name holds " | " is never read as answered: one wish of `night10_fallcalmlong_run` stays open, plan 089-03 stays blocked | `wishes.py:21-23,42-55`; `components/INDEX.md:253` |
| g4 | `register/held.json` frozen at topic 44's 20 books: 3 of v27's 37 strategies in it | `register/held.json` |
| g5 | `analyse.py:210` takes the coins a `same-idea-on:` block may name from every capital word of `data_available.md` (19 coins of 66, plus VIX, FRED, ...) | `07_common/helper/analyse.py:210` |
| g6 | steps 1 and 2 are told a strategy reads the run's other coins and market series; step 3's prompt still calls "another coin" untestable; step 2's prompt keeps "needs two coins at once" as a no-ideas example | `03_test_plan/helper/system_prompt.md`; `02_ideation/helper/system_prompt.md:46-47` |
| g7 | which portfolio the host trades: `common/live_file_records.py` says `v8_24coins`, `deploy/trading_bot/install.sh:85` writes `v8_20coins` | |
| g8 | the host runs `4342b228232` (2026-12-10), older than master (the 0.01 USD minimum, 2026-12-18): no record of an update | `06_live.md` |
| g9 | no record of any host run in git (paper, live): the live facts are card text only | `git ls-files trading-bot/live_runs` |
| g10 | records the data cards cite exist in no branch: `NIGHT_20261218_DATA_SOURCES_RUN.md`, `runs/night_20261218/data_sources/`, `NIGHT_20261217_COIN_SELECTION_RUN.md` | |
| g11 | the conductor still starts `run_brief` without `--need` (by design tonight, the designer); `loop.jsonl` does not log the group and w that decided a pick | `conductor.py:261`; `loop.py:323` |
| g12 | the cards' suite: 685 tests collected and passed on this branch's base, not "707 passed, 2 failed" (see the journal) | |

## Journal (UTC)
- 03:31 the ask received; branch `f1221-clean-up` created from `0463b190fbd`.
- 03:37 the cards' tests at the base (`pytest -n 2`, 27 min 56 s): **685 passed, 0 failed** (685 collected; the 2
  night-merge replays pass here). The designer expected 707 passed, 2 failed: a different count, not explained here.
- 03:40 three read-only reviewers on the cards the night's branches changed (their tables in `f1221_clean_up/`).
- 05:09 the review's 8 errors fixed; tests after: 563 passed, 0 failed; pushed.
- 04:10 c1 re-proven on today's state: facts on v8 with the code before and after: `days.csv`, `facts.json`,
  `facts.md` byte-identical. The 7 commits carried over (3 files' conflicts resolved); pushed.

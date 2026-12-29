# Path to live: tests 1 to 4 of a strategy and of a portfolio version (function card)

(Function card, `../../HOW_WE_DESIGN_A_CARD.md`; no model call, so no prompt, model or variant sections. **The definitions, the questions, the answers and the rules are in one
place, `../../common/path_to_live.md`** (agreed with the operator, 2026-12-22); this card says how they are run. Built 2026-12-22.)

## Business objective, one question
**Which of the possible answers does a strategy, or a portfolio version, get at each test on its way to live?**

## How to call it
| Test | Who asks it | Command |
|---|---|---|
| 1, strategy candidate | the builder, for every candidate, before each build | in `../combine/helper/update.py` (`enter`): steps 5 and 6 as before, then `helper/tradable.py` |
| 2, portfolio candidate | by hand, on a version built | `VENV_PYTHON orchestration/path_to_live/helper/path_to_live.py VERSION --test 2` |
| 3, choice | by hand, after CANDIDATE | the same, `--test 3` |
| 4, final test | by hand, after BETTER, once | the same, `--test 4` (runs the engine on the unused days: about an hour) |
| 5, go-live | the live session | `live_preparation/` |

## Input
The register and the common records; the version's `portfolio.json` and `honest.daily.csv.gz`; the live file (its coins, read only); the coins' price files and their first day on Kraken Futures.

## Output
`../combine/portfolios/<VERSION>/path_to_live.json`: per test asked, the answer, its figures, the coins and dates read, the time and the commit. Test 4's days:
`../combine/final_tests/unused_days/<VERSION>/`. The builder keeps the strategies refused by test 1 in the version's `left_out`, and what it looked at without building in `portfolios/unchanged.json`.
**The days each answer rests on are kept** (the operator, 2026-12-29; `../../04_backtest/card.md`, "A complete record"): test 3's in
`portfolios/<VERSION>/test3_new.csv.gz` and `test3_live.csv.gz`, test 4's in `strategy_coin_days.csv.gz` beside its `days.csv`. A test reads only
complete, up-to-date records: on any other it stops and says which.

## What each part reuses
| Part | From |
|---|---|
| the five measures | `../combine/helper/final_test.py`, `portfolio_checks` (step 6's own function and bars) |
| what the bot accepts, and its warm-up | `trading-bot/live/` (`portfolio.load`, `portfolio_run.Start`, `Fed`): called, not copied |
| a version as traded live | `../../common/portfolio_book.py`, on the file written by `trading-bot/live/tools/portfolio_from_research.py` in a scratch folder |
| the unused days | `../forward_record/` (frozen version, one line a day) |
| the replay without hindsight | `../portfolio_rule_judge/` |

## Quality criteria
On known cases (2026-12-22): 283 of 290 candidates enter; v27 NOT A CANDIDATE (022-04's history), no answer at test 3 (200 backtests missing), and on the 110 days read on 2026-12-21, a limit of -0.71 %. Tests: `helper/test_path_to_live.py`.

## What this function does not do
Write a live file, switch the bot, run the missing backtests, or judge the live version once it trades.

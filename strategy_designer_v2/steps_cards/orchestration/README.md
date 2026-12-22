# Orchestration: the functions that chain the steps

The steps are used exactly as validated; an orchestration function only calls them in order and passes their files
from one to the next. One folder per function, named after it, with the same layout as a step: `card.md`, `helper/`,
`validation/reading.md` once validated, and its output for a named run in `<name>_run/` (or by what it works on:
`combine/portfolios/<v>/`, `forward_record/<v>/`, `portfolio_analysis/<v>/`, `research_loop/<name>_campaign/`). A function card keeps the
step card's spine (objective, input, output, definition, storage, how to call it, done when) and replaces what only a
model step needs (prompt, model variants) with what a function needs (its turn, its rules, failures, state, visibility).

| Function | Card | Starts from | What it does | Status |
|---|---|---|---|---|
| `run_idea` | `run_idea/card.md` | one idea | steps 3 to 7, once, with its journal, logs and consumption | met on its fixed input (scope 1) |
| `loop` | `loop/card.md` | one idea, or the ideas already written in the run | `run_idea`, then picks one of step 7's ideas and runs it again, until a stop rule | met on demo_run, budget 4 USD: 3 turns, stopped on the budget (scope 2) |
| `select_next` | `select_next/card.md` | a run | ranks the ideas written in the run (by step 2 or a step 7 line) and not yet tested, by group (1: a brief's own ideas; 1.5: in a run that serves a need, the follow-ups of an idea the judge says reduces the cause; 2: the other follow-ups whose parent's book differs from the held books, w > 0.5; 3: the rest), then by priority = score × w (score: the record of the line that wrote it / (1 + its generation); w: that difference, 0.5 when unknown); the run's subject first (a discovery's ideas after the run's own briefs' ideas, 2026-12-18); an idea whose record read data since corrected is a candidate again | met on demo_run (called by `loop`) |
| `unseen_test` | `unseen_test/card.md` | an idea confirmed and profitable | its plan unchanged on every unseen period (steps 4, 5 with its own measure, 6); whether it holds (called by `run_idea` after step 7, except in a `--data-use 2` run, where step 9 replaces it) | validated: `unseen_test/validation/reading.md` |
| `run_brief` | `run_brief/card.md` | a brief, a theme or a source | step 1 (theme or source only), step 2, then `loop` over one queue fed by step 2 and the step 7 lines; `--data-use 2`: the run in the new data use (`common/data_use.md`: research coins and windows, step 9 then 10); `--target-box`: the run's direction (a box, kinds of idea, or `auto`); `--need C`: the run serves reasoning campaign C's need, and every backtested idea is judged by `reasoning/check` (through `reasoning/check/helper/in_run.py`) | met on night_run (scope 3): `run_brief/validation/reading.md` |
| `ideas_similarities_check` | `ideas_similarities_check/card.md` | a confirmed book (step 5 confirmed), paying (step 6 profitable enough) or not | keeps its returns in a register of books and compares it with every held book and with holding: its nearest relative, how much that book explains, who acts first, what is left (topic 41) | met (`validation/reading.md`); `run_idea` calls it for every confirmed idea; `select_next` reads it (the parent's difference) |
| `common_record` | `common_record/card.md` | a candidate's plan (confirmed, profitable enough, in a `--data-use 2` run) | step 9: its plan, config unchanged, on the 25 coins of the common records (`common_record_coins()`; the portfolio group is 35 since 2026-12-18) over the research windows, then steps 5 and 6 on it, so every candidate is measured on the same data (called by `run_idea`) | built 2026-11-26 (`../runs/BUILD_A4_COMMON.md`) |
| `combine` | `combine/card.md` | the candidates' common records | steps 10 to 12: a new portfolio version by rule when the candidates, the rules or a record change (`update.py`, called by `run_idea` and `night_merge`), ready when its Sharpe beats holding, then the final test on the final coins, once, by hand (`final_test.py`) | built 2026-11-26 to 12-01; versions v1 to v27, `a1218_today`, `a1218_distinct_bets`, `a1218_distinct_bets_full` (`combine/portfolios/`); two final tests made (`combine/final_tests/`: `final_XLM-SOL-DASH-UNI-LINK-FET-SHIB`, `final_ICP-CVX-QNT-MANA`, 2026-12-18) |
| `night_merge` | `night_merge/card.md` | the night's branches | merges them into the working branch by one rule per shared file (the components file class by class, the appended files line by line, the register by key, derived files rebuilt), checks nothing is lost or invented, runs both test suites (next steps 3g) | met 2026-11-25 (night 6 replayed: `night_merge/card.md`) |
| `forward_record` | `forward_record/card.md` | a portfolio version | runs the version's strategies, frozen, on the days after it was built (step 9's runner), and appends the portfolio's and holding's daily returns to one file per version; an update only adds days (next steps A9) | built 2026-11-27 (`../runs/BUILD_A9.md`); v4's record started, 0 days |
| `path_to_live` | `path_to_live/card.md` | a strategy, then a portfolio version | asks tests 1 to 4 of `common/path_to_live.md`: could the live bot trade it, is the portfolio a candidate, is it better than the live one, does it hold on the unused days; writes each answer in the version's `path_to_live.json` | built 2026-12-22 |
| `portfolio_analysis` | `portfolio_analysis/card.md` | a portfolio version | its result by window (weak windows by step 6's rule read on each window), by box and by kind of idea, the contributions that add up to it, the supply beside each cell, and the next run's direction (topic 59) | built 2026-11-30 (`../runs/B24_BUILD_RUN.md`); called by `combine/helper/update.py` after each new version |
| `regime_or_strategy` | `regime_or_strategy/card.md` | a portfolio version or one backtest record (optional windows) | whether a result's loss is the regime's (its label was late) or the strategy's (its label held), by box and by window, one line per element | built 2026-12-02 (`../runs/REGIME_OR_STRATEGY_TOOL_BUILD_RUN.md`); **on demand only**, by hand (operator, designer); no step or orchestrator calls it |
| `research_loop` | `research_loop/card.md` | a campaign (its launch parameters) | the conductor: from the campaign's journal and git, which finished loop runs to merge (one at a time, in order), the free slots' targets (the direction's ranking with the failed tries, distinct boxes), the day's budget, the stop after the portfolio stops changing; a Claude session executes what it prints (topic 60) | built 2026-12-02 (`../runs/RESEARCH_LOOP_BUILD_RUN.md`); 4 campaigns started, 3 of them launched runs; each stopped (the last 2026-12-07) |
| `portfolio_rule_judge` | `portfolio_rule_judge/card.md` | one or more portfolio rules (by name) | walk-forward on the 25 coins of the common records: each rule rebuilt at every window's end from what was known then (step 6 read only on the past), run on the next window; 2018-2026 at a 20 % fall, by sub-period, window by window against another rule, over its own tie-breaks; the honest figure of every version | built and proven 2026-12-18 (`../runs/NIGHT_20261218_PORTFOLIO_RULE_RUN.md`); called by `combine/helper/update.py --honest` and after each new version |

**The judge in a run** (`../reasoning/check/card.md`): in a run started with `run_brief --need C`
(`loop/<run>/need.json`), `run_idea` judges every backtested idea, whatever steps 5 and 6 say: does it reduce the cause
of C's need (`run_idea/<run>/judge/<id>.json`, the row's Judge column)? Line 7.d and `select_next` (group 1.5) read the
answer; a run without a need is not judged. One run has served a need: `v8coins_direction_run` (started by hand with
`--need`); the research loop's conductor does not pass `--need`.

The speed study (how long one idea's run takes and how to make it faster; topics 21 and 33) is a study, not a function:
its notes moved to `../topics/33_review/duration/` on 2026-11-21 (round 1: files 1 to 9; round 2: files 10 to 14).

## What the manual orchestration did that the next functions should keep (2026-11-15)
From the overnight run and the step 7 validation loops, run by hand:
- **Do not test an idea twice in a run** (same text, same data): lines proposed the same idea more than once. Kept: `select_next`.
- **Compare an idea's result with its parent's** (for example 002-03: Calmar 0.39 before the repair, 0.92 after): it
  is how a line was judged relevant. The row's `parent` field makes it possible. Not built: the table has both rows, not the comparison.
- **Stop rules:** kept in `loop` as: the operator, an optional budget, no candidate left (no default limit, operator 2026-11-16).
- **The order of the ideas to try**, not by step 7's own numbers (inflated by its search). Kept: `select_next`'s score.
- **A result produced by an earlier version of a step is stale** (the sizing rule made earlier backtests outdated).
  To design.
- **Test a confirmation or a profitable book on data the analysis never saw**: half the night's confirmations did not
  hold on other coins. Kept (2026-11-18): `unseen_test`, on dates no fold covers.

# Common: definitions shared by several steps

One definition, one file: a step that needs it reads it here, so the steps cannot drift apart (operator, 2026-11-14).

| File | What | Read by |
|---|---|---|
| `idea_definition.md` | what an idea is (its regime included) | step 2, step 7 |
| `idea_category.md` | **proposed 2026-11-30 (second version), not in force:** an idea's category as five standard questions (the information used, the source of return, compared with what, the horizon, the method) and the signal's form apart, each with a fixed list and the rule that classes a component and an idea | the census B21 (`runs/B21_RUN.md`); no step yet |
| `data_available.md` | the coins and folds the workflow has data for | step 7.b (an idea on more data) |
| `backtest_record.md` | what a backtest records: its columns, their meaning, their limits | steps 3, 5, 7 |
| `lib.py` | the code shared by the helpers: the closed-book model call, atomic writes, a file's header, the idea fields step 3 reads, reading a shared definition and pasting it where a prompt names it (`{{NAME}}`); the regimes' names and conditions; a helper started by another helper ends when that one ends (no orphan writing after a stop); the exploration and check folds and their windows in a record (`explore_and_check.md`) | every step's helper |
| `idea_created_from.md` | what an idea is created from (a brief or another idea), and how its id carries the track: line, analysis, ideas written together, generation | step 7's code (it writes the ids), the orchestration |
| `forecast.md` | how a config turns its components into a forecast and a position (`standardise` scales, it does not centre; the weighted mean; centring needs an offset; the recorded raw and transformed values); the holding period (7); the gap rule, what a book does when bars are missing (8) | steps 3, 5 |
| `data_use.md`, `coins.md`, `coins.py` | which coins and years each research step uses (`data_use.md`); the universe, the categories, the final draw (`coins.md`); in code: the groups, a run's research draw, the 90-day and hole rules, a run's `data_use.json` (`coins.py`) | `run_brief --data-use 2`, step 4 (`--data-use`), `run_idea`, `lib.py` (the halves) |
| `verdicts.md` | step 5's five answers (confirmed, inconclusive, no effect, not observable, mismatch), the rule of "no effect", and how an old "rejected" is read | step 5's code, step 7's lines (their entry), `run_idea`, the run viewer |
| `explore_and_check.md` | exploring and checking on different years: step 7 explores folds B and C, step 5 checks a confirm's direction on folds A and D, and when the check is not judged; in the new data use, the explore half (before 2022) and the check half (from 2022) | step 5, step 7 |
| `regime.md` + `regime.py` | the kind of period a coin is in (the trend on its 200-day mean, the agitation on its 90-day swing, each held 20 days): the six regimes, an idea's regime (its trend, its agitation or both), a regime specialist, the boxes, the regime map, a regime's measures after a backtest; `regime.py` is the one calculation; how step 3's code builds it | steps 1 to 7; step 3's and step 4's code, the regime map, the boxes |
| `target_box.md`, `target_box.py` | a run's target box (a regime and a side): the rule that chooses it (share of market days on the 25 portfolio coins / (1 + strategies naming it exactly)), the run's file, the brief's check, the theme note (the box in the prompts), whether an idea acts in it (B2.1) | `run_brief --target-box`, step 2, every step 7 line, `loop` |
| `theme.md` | a brief's theme (situation and effect), an idea on or off the theme, a theme found real or not real, a discovery (topic 50) | lines 7.b, 7.c, 7.e, 7.g; `orchestration/loop` (a discovery becomes a brief) |
| `unseen_dates.md` | the dates no fold covers, the unseen periods (one windows file each) and the rule "holds" | `orchestration/unseen_test`, the operator |
| `measures.md` | how the workflow measures (returns counted once, holding, the book, Sharpe, Calmar, t-statistics) | steps 3, 5, 7; step 6's code computes the book the same way |
| `bets.py` | where an idea makes a bet on a record (the holding period's rule) and the band it trades with | `idea_size.py` (step 5); the book's diagnosis (`../topics/34_review/book_diagnosis.md`, a discovery tool of topic 34, not a step) |
| `idea_size.py` | the size of an idea (`measures.md`): unusual move per case, normal drift, total, strength | step 5 (step 7 reads its `size.json`) |
| `engine_changes.md` | the engine changes that can change a backtest's results, one dated line each (old runs stay as recorded) | anyone reading an older record; the readings of reruns |

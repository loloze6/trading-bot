# Function card: common_record (orchestration, 2026-11-26)

(Step 9 of `common/data_use.md`, build plan part 4; built from `unseen_test --coins`, the closest existing mechanism.)

## Business objective, one question
**What does a candidate do on every coin of the common records, over every research window, so that every candidate is measured
on the same data and the portfolio is built from records that compare?**

Why (`common/data_use.md`, 1.2 and 4): each run finds and checks its strategies on its own 12 coins; a portfolio built
from records on different coins compares strategies on different markets. Step 9 gives every candidate one record on
the same 25 coins and the same windows. It records; it decides nothing (steps 10 to 12 read it).

## Input
- One candidate's plan: `03_test_plan/<run>/plans/<id>.md` (and its config beside it), and its in-sample
  `05_verification/<run>/verdicts/<id>/measure.py` (step 5's criterion, applied again unchanged).
- The coins: `common/coins.py`, `common_record_coins()` (25 coins, `RECORDED`; the final group left out). The
  portfolio group (`portfolio_group()`) is 35 coins since 2026-12-18; the 10 that joined wait for `coins.md`, Open 3.
- The windows: `04_backtest/windows/research_2016.json` (32 windows of 4 months, 2016 onward).
- The usable windows: `common/data_use.md`, section 3 (`coins.left_out`): one count, made before the engine runs, the
  same as step 4's.
- A Python environment with `trading-bot/requirements.txt`.

## Output
The candidate's common record, its step 5 and step 6, and its result file and index line (see Storage). The fixed
interface: the portfolio's builders read these paths and fields.

## What a common record is
**The candidate's plan, config unchanged, run by the bot's backtest on every coin of the common records over the research windows,
a coin in a window only when the window is usable for it (`common/data_use.md`, section 3: after the coin's first 90
days, its history covering the warm-up the wrapper loads for the plan, no hole of more than a day); then step 5's
measure on it (the plan's
own `measure.py`, no model call: information) and step 6's check.**
- **Same windows, same numbers:** `wK` is the K-th window of `research_2016.json` for every coin, so one K is one
  period (step 6's "one window left out" needs it). A coin listed later starts at a later K: SUI at w23.
- **A window left out** is listed in `run.md` with its reason and counted on the index line, in step 4's words
  (`SUIUSD 3/32 (29 left out by the data use)`), before any engine call (next steps A12, 2026-11-27). **Anything else
  the engine cannot run** (no file for the bar size) is written in `run.md` with the engine's reason, as in step 4.
- **It decides nothing:** no step 3 to 8 reads it.
- **Complete, or not used** (the operator, 2026-12-29): its `completeness.json` says which windows are done, impossible
  or missing and what it was made with (`04_backtest/card.md`, "A complete record"); the portfolio's builders refuse a
  record that is incomplete or out of date.

## The fields of the result (`<id>.json`)
1. **plan, run, id, record, windows_file:** what ran and where its files are.
   - For: the builders find the record and its plan. Without it: the record cannot be traced to its plan.
2. **coins_asked, coins_run, coin_windows, windows_run:** the 25 coins asked, those that ran at least one window,
   the windows each ran, and the (coin, window) pairs in all. **record_state** (2026-12-29): "complete", or why the
   record may not be used, as it was when made (the readers ask again).
   - For: the record's completeness. Without it: a coin missing looks like a result.
3. **step5:** step 5's status, main measure and its statistic on the common data (information only).
   - For: whether the effect keeps its direction on all coins. Without it: four folders to read.
4. **step6:** step 6's status, its measures (Sharpe, minus holding, mean daily return, one window left out, Calmar,
   trades per day) and its informative measures.
   - For: steps 10 and 11 (the portfolio). Without it: each builder recomputes the book.
4b. **category** (2026-11-30, topic 59): the idea's category, from its plan (`../../common/idea_category_record.md`).
   - For: the portfolio's analysis by kind of idea. Without it: each reader classes the idea again.
5. **seconds, made_utc, commit:** the engine time, when the record was made, and the code that made it.
   - For: the time estimates and the audit. Without it: no way to say which code made a record.

## Storage and naming
```
orchestration/common_record/
  card.md                      this card
  INDEX.md                     one line per record: <run>/<id>: coins, coin-windows, step 5, step 6, seconds
  helper/
    common_record.py           one plan -> step 4 on the common data, chart files, step 5 (--measure), step 6;
                               --register --shard i/n: the register's paying books
    test_common_record.py      tests of its own logic (no backtest, no model call)
  <name>_run/<id>.json         one candidate's result
The steps' files, in the run's usual folders, under common/:
  04_backtest/<name>_run/common/backtests/<id>/        run.md, config.json, <SYMBOL>/wK/, <SYMBOL>/windows/,
                                                       periods.zip (since 2026-12-20),
                                                       chart_bars.csv.gz, chart_trades.csv.gz (committed names)
  05_verification/<name>_run/common/verdicts/<id>/     result.json, verdict.md, measure.py, size.json
  06_profitability/<name>_run/common/checks/<id>/      result.json, check.md
```
As in every record, the windows' large files (`wK/*.gz`) stay local; the chart files are committed (a candidate is
worth a chart), so the record is read on any machine (`orchestration/combine/helper/boxes.py`, `coin_days`). Since
2026-12-20 a new record's per-period files (`wK/` manifest, metrics, forecast distribution; `windows/` engine log,
protocol summary, trade diagnostics) are packed in `<id>/periods.zip` (committed, lossless; `common/record_files.py`,
read loose or packed) once its windows ran. On 2026-12-21 no record is packed yet.

## Who calls it, and when
- **`run_idea`**, right after a strategy becomes a candidate (step 5 confirmed and step 6 profitable enough, read
  from their result files) and its chart files, **only when** `orchestration/loop/<run>/data_use.json` exists with
  `"version": 2` (the loop's data-use mode). Any other run is unchanged. Journal line `common_record`; the row's field
  `common_record` (in `table.json`, not a column of `table.md`).
- **The operator, for the existing candidates:** `--register --shard i/n`, every `paying` book of
  `orchestration/ideas_similarities_check/register/books.json` (148 on 2026-12-18). **Its plan and `measure.py`**
  (designer, 2026-11-27): each found by the plan id in the book's own run first; else in the one other run whose
  plan's config equals the book's record config (`04_backtest/<run>/backtests/<id>/config.json`); none or several:
  refused, the message naming them, and the shard goes on; several matches whose plan and `measure.py` are
  byte-identical are one plan (the first in sorted order; the result's `plan_found_in` lists them). Why: a run that reran other runs' plans
  (`paying_rerun_run`) holds only steps 4 and 6. On 2026-11-27: 85 books in their own run, 32 in one other, 3 in two
  identical runs (`hold2_rerun_run` and `hold_paying_run`). The result's `plan` and `measure` say
  which files were used.

## How to call it
```
python3 orchestration/common_record/helper/common_record.py PLAN --run NAME_run --python VENV_PYTHON
python3 orchestration/common_record/helper/common_record.py --register --shard i/n --python VENV_PYTHON [--only KEYS]
python3 orchestration/common_record/helper/common_record.py --register --keys-file FILE --shard i/n --python VENV_PYTHON
python3 orchestration/common_record/helper/common_record.py --stale --shard i/n --python VENV_PYTHON [--only KEYS]
```
- `--stale` makes again, in full (steps 4, 5 and 6), every common record that is incomplete or out of date, and no other:
  the old files are removed first (git keeps them). In full, because steps 5 and 6 answer again only on the bars, and
  those stay on the machine that made them. A stopped shard is resumed by calling it again.
- A light working copy makes it faster: the engine asks git for the state of the repository at each start, 11 s with the 1.9 million
  files of `04_backtest/`, under half a second in a
  `git worktree` cut by `git sparse-checkout set --cone --sparse-index` to `trading-bot`, `strategy-research` (the engine imports its
  recorder), `live_preparation`, and `steps_cards` without `07*` and with only `helper`, `windows` and `*/common` of `04_backtest`.
- The environment (`common/pinned_environment.md`, E16, 2026-12-02): the helper runs only on the pinned venv; started with another Python and `--python VENV_PYTHON`, it starts again on the venv, so every step it starts with its own interpreter runs there too; with no `--python` (a helper that takes none) it refuses.
- A step whose output exists is not called again (step 4's: `run.md` and one window run); a book whose result exists
  is not run again. So a stopped shard is resumed by calling it again.
- Step 4 is step 4's own code (`04_backtest/helper/run_backtest.py`: `protocol` and `run_part`, unchanged), called
  once per coin on its usable windows, as many coins at once as the machine has cores. Each call carries the record's
  whole coin list (those left out included), for a strategy that reads the other coins (`common/run_coins.md`).
- `backtest(plan, python, dest, windows, coin_list, usable=...)` is also step 12's runner (`combine/helper/final_test.py`,
  on the final coins) and the forward record's: its name and arguments are fixed.
- Shards run at the same time on one machine: each index (step 4's, 5's, 6's, this function's) is written under a lock
  file in the system's temporary folder.

## Why this cannot leak
No rule changes how a bar is read: each window is its own `run_backtest` call with its own dates, warm-up and holdout
guard, as in step 4. The 90-day rule reads each coin's first day only. **The final group's coins are never read:** the
coins come from `common_record_coins()`, which leaves them out, and the helper's code never names them (a test says so).

## The AI
None: code only; step 5 is called with `--measure`, so no model call. Cost: 0 USD; engine time only (see the build
record `runs/BUILD_A4_COMMON.md` for the time per candidate).

## Quality criteria
- Every usable (coin, window) pair is run; every other pair is listed as left out with its reason; none fails for a
  short history.
- `wK` is the same period for every coin.
- A second call makes no step call.
- No final coin is read.
- `run_idea` without `data_use.json` gives the same files as before.

## Fixed inputs for the iterations
night 8's `060-01.g1.d2.d1_own-range-close-height-fade_1d` and `058-03.e1_calm-rise-stretch-ten-days_1d`
(`night8_risingagitated_run`, both paying).

## Variants compared
None.

## Who judges the output
Code records; steps 10 to 12 and the operator read it.

## Done when
The two fixed inputs have their records with every field; the tests pass; `run_idea` without `data_use.json` gives the
same files as before on a fixed plan. Status: see `runs/BUILD_A4_COMMON.md`.

## Open (for the operator)
- ~~Data quality rules 3.2 and 3.4 of `data_use.md` not applied here~~: applied since 2026-11-27 (A12: one count for
  steps 4, 9 and 12). **The records made before** (the 118 candidates of part 6) hold the windows the engine ran then:
  on a coin whose file is recorded from its first trade, about 3 windows more than the rule now gives (the engine
  accepted them with half the warm-up), and XRP's window with a 2-day hole. Since 2026-12-29 such a record is
  refused until it is made again (`--stale`; topic 84).
- **The count reads the daily file's dates**, for every bar size; an hourly plan on a coin whose hourly file
  starts later gets "the dates were not fetched" in the windows before it (recorded, not dropped).
- **The candidate of A2** (confirmed, failing step 6 on Calmar alone) is not called by `run_idea`: A2 is not agreed.
  For A2's test (`runs/A2_TEST_RUN.md`, 2026-11-29) their records are made by hand with `--keys-file` (a list of
  register keys of any kind). Since 2026-12-20 the rules in force (`distinct_bets`, `update.py` `candidates`) also admit
  a Calmar-only book (step 5 confirmed, step 6 failed on its Calmar alone) that has a common record; any other book
  that is not `paying` is in no portfolio version.
- **Open (found 2026-12-21, not decided): a Calmar-only book of a new run never gets a common record.** `run_idea` calls
  step 9 for confirmed and profitable-enough books only (`run_idea.py`, step 9's call), while the rules in force admit
  Calmar-only books that have one; the night's 3 were made by hand with `--keys-file` (`ed27b447f89`).

## What this function does not do
It does not choose candidates, change a plan, build or judge a portfolio, or read the final coins.

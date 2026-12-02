# The final test's report (2026-12-02): one plan rule with step 9, a report, the operator decides; build and proof

(Branch `final-test-report`, from `ccr-6624e33e-aakrpv`. The operator's decisions of 2026-12-02, through the designer.
**No final coin was read or backtested; `orchestration/combine/final_tests/` was not written; the final test was not
run on v8.** Every proof below runs on hand-made records or on portfolio coins standing in for the final group.)

## Purpose and expected outcomes (written before the build's proof)
**Purpose:** make the one-time final test (step 12) safe to start and useful to read: it must not stop half-way with
the final group used, it must report enough for the operator to decide, and it must not decide by itself.

**Expected:**
1. **The plan rule:** each book's plan and step 5's measure.py found by `common_record.find_plan`, as step 9 does;
   v8's two `paying_rerun_run` books found in `validation_run` and `night3_1h_run`; a version with a plan that cannot
   be found refused before the mark (no `final_tests/` file written).
2. **The report:** (a) step 6's five checks (value, bar, passed) on the portfolio's daily returns at its weights, on
   the stand-in final coins, beside holding; (b) the portfolio's analysis, parts 1 to 4, in the final test's own folder,
   with no supply and no direction, and `portfolio_analysis/<v>/` untouched; (c) the same checks on the portfolio
   coins, side by side with (a).
3. **The decision:** the record says "result; the operator decides go or no-go", the workflow's bar is shown as met or
   not met, the `decision` field is empty; nothing else is started.
4. **No change elsewhere:** step 6's refactor (`judge`, one function for a book and a portfolio) gives byte-identical
   checks on fixed records; the analysis's new `records` parameter gives byte-identical files on v8.
5. The cards' tests all pass.

## What was built
| Where | Change |
|---|---|
| `orchestration/combine/card.md` | step 12's row; a new section "The final test": the plan rule, the refusals, the report (a), (b), (c), the bar as information, the operator's decision, what follows (step 13; the research not restarted) |
| `06_profitability/card.md` | "On a portfolio": the five measures on a portfolio taken as one book (every day, holding on the same days, the windows by number, trades over the portfolio's coin-days) |
| `common/data_use.md` | steps 12 and 13 of the table |
| `live_preparation/00_plan.md` | stage 0 |
| `combine/helper/final_test.py` | `plans` (find_plan for every book), `refusal` (a plan not found), `run_book` (the plan given), `portfolio_checks`, `trades`, `report_text`; the record's `plans`, `workflow_bar`, `says`, `decision`, `report`, `after`; no `go` key; `coin_list` (a proof's stand-in coins: a function parameter, not a command option) |
| `06_profitability/helper/check_profitability.py` | `judge`: the five measures, taken out of `check` unchanged |
| `portfolio_analysis/helper/analyse_portfolio.py` | `records` (default `common`): on a final group's records, parts 1 to 4, written only in the folder given |
| `combine/helper/test_update.py` | plans in the fixture; the report and the decision; a plan in another run; a plan not found refused before the mark |

## Reading: which expected outcome happened (counts)
| Expected | Happened |
|---|---|
| 1. the plan rule | **yes.** End to end (below): the four books' plans found by `find_plan`, `001-01` in `validation_run`, `018-05` in `night3_1h_run` (written in the record, `plans`, with `found_in`); the 1h book ran on its plan from `night3_1h_run`. A version holding a book whose plan no run holds (`nowhere_run`): `refusal` names it, `final_test` exits before the mark, no `final_tests_vU/` folder written. Hand-made tests: the same two cases. |
| 2. the report | **yes, every part.** (a) and (c): the five measures with value, bar, passed, side by side; (b) `analysis/` holds `analysis.md`, `periods.csv`, `contributions.csv.gz`, and no `supply.csv` nor `direction.json`; `portfolio_analysis/` untouched (written only to the folder given; a call with none refuses). |
| 3. the decision | **yes.** `says`: "result; the operator decides go or no-go"; `workflow_bar.met` shown, `decides`: "nothing: information"; `decision` all empty; no `go` key in the record nor in `measures.json`; the INDEX line ends "the operator decides". Hand-made test: the only command started is `git rev-parse` (no run, no research loop). |
| 4. no change elsewhere | **yes.** Step 6, old code (this branch's start) against new on the same records, every file compared (`diff -r`): identical, 20 checks and the index (36 local records with bars, none holding a final coin; 16 share a name with another record and were overwritten in the same order by both). The analysis of v8, old against new (`--out`), 5 files: identical. |
| 5. the cards' tests | **yes: 335 passed** (the whole suite on the pinned venv, after the last change; 333 before this build, 2 new) |

**The end-to-end proof** (`final_test_report_build/proof_e2e.py`; its small outputs beside it: `summary.json`, `report.md`, `analysis.md`): a stand-in steps folder in the scratch space (links to the real plans, verdicts and common records, read only; its own register copy, portfolios and `final_tests/`); a hand-made version `vT` of four v8 books at v8's weights (074-01.b1.d2 1d, 030-03 d1 1d, and the two `paying_rerun_run` books 001-01 c1 1d and 018-05 b1 1h); **BTC, ETH, LTC standing in for the final group** (`coin_list`), the real engine through `common_record.backtest`. Records: 11,684 bars for each 1d book, 266,319 for the 1h one; 8,602 trades counted (forced closes out).

| Measure (vT, 4 books) | Bar | (a) the 3 stand-in coins | (c) the 25 portfolio coins |
|---|---|---|---|
| Sharpe | above 0 | 1.70 | 1.92 |
| Sharpe minus holding's | above 0 | 0.61 | 0.86 |
| Lowest Sharpe, one window left out | above 0 | 1.57 | 1.75 |
| Calmar | above 0.75 | 1.67 | 2.20 |
| Trades per day | at least 0.01 | 0.74 | 0.59 |

(b) on the stand-in coins: 10 weak windows of 32. **These numbers prove the mechanics only:** BTC, ETH and LTC are portfolio coins, so (a) here is not new data and says nothing about v8.

## Step back
The final test can now be started on v8 without stopping half-way on a plan, and it ends on a report, not a verdict.
One thing remains open from `FINAL_TEST_PREP_RUN.md` (finding 2): the hourly and 4h files end 2025-12-31, so the 1h
and 4h books have no bars in w31 and w32 on any coin; to decide before the test (designer, operator).

## Untested
- The final test on the real final coins (by the brief: not run, no final coin read).
- `report.md`'s formatting of the yearly return and worst fall as percentages was changed after the proof (a display
  change; the copy beside this file shows the earlier raw fractions); the hand-made tests cover the new text.
- The record's commit is empty in the proof (the stand-in folder is not a git repository); in the real test it is read
  in `steps_cards/`.
- The analysis's category columns on the final records read the same category files as on the portfolio coins; not
  compared separately.

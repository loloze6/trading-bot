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

## Reading
(below, after the proofs)

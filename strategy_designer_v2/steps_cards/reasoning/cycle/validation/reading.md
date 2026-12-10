# Reading of the cycle's proof (2026-12-10, with stubs)

## Purpose and expected outcomes (written first: `../card.md`, "Done when", commit `27db5e4bade`)
Show that the cycle chooses by the rule, calls the steps in order, keeps its register, journal, report and index,
stops on the budget and resumes without calling a finished step again, reports (does not run) pipeline and untestable
plans, and lists the aspects not tested. No model call, no backtest: the steps are stubs (`../helper/stubs/`) writing
files in the contracts' shapes, each costing what the fixture says.

## The tests (`../helper/test_cycle.py`): 11 passed (9 at the build; 2 added for the `rule` plan kind, 2026-12-10)
| Item of "Done when" | Test | Result |
|---|---|---|
| 1. untested aspect first | `test_choose_untested_aspect_first` | passed: the `information` pipeline (0 verdicts) before the `market` comparison (1 verdict) |
| 1. cheapest kind, then oldest | `test_choose_cheapest_kind_then_oldest` | passed: H002 (comparison), H003 (comparison), H001 (change), H004 (pipeline), then none |
| 1. reopened with its redo | `test_choose_reopened_comes_back_with_its_redo` | passed: after `reopen`, H001 is open, next test H001.2 of the redo's kind; its plan is the redo copied (no plan_test call); then judge, read_test, challenge |
| 2. four turns | `test_campaign_four_turns` | passed: the call log is exactly diagnosis, then 4 × (plan_test, compare or judge, read_test, challenge) on H001, H003, H005, H002; 17 journal lines of calls + the stop; 1.70 USD; 4 index lines |
| 3. budget, then resume | `test_budget_and_resume` | passed: budget 0.35 USD stops before challenge H001 after 4 calls (0.40 USD); rerun at 10 USD: 21 calls in all, each (step, test) once, the stopped turn finished first |
| 4. pipeline, untestable | `test_pipeline_and_untestable` | passed: only plan_test was called for both; statuses "awaiting the pipeline" and "untestable"; brief and request in the report |
| 5. aspects not tested | `test_report_aspects` | passed: "Tested: 2 of 10"; the 8 others "not tested" with why; "dead end" absent |
| (rule plan) | `test_choose_rule_costs_as_pipeline`, `test_rule_plan_awaits_the_operator` | passed: `change` before `rule`; `rule` and `pipeline` equal (the oldest first); a rule plan is not run, the hypothesis "awaiting the operator", listed under "Rule changes proposed" |
| (failures) | `test_failure_stops` | passed: a failing judge stops with exit 1; on resume it is called again, plan_test not |
| (command line) | `test_command_line` | passed: `--steps`, `--root`; bad campaign, budget 0, turns 0 refused |

## The proof's campaign (`../proof_run/`)
Six hypotheses in the style of the step back of 2026-12-09 (market, execution, regime, portfolio, information,
ideas); H002's reading writes a child (H007, judge); H004's challenge reopens it with a comparison as redo; H005's plan
is untestable (funding); H006's plan is a pipeline brief. Run twice from the command line, with the system `python3`
and `--python` the venv (the pinned re-start worked):
```
python3 reasoning/cycle/helper/cycle.py --campaign proof --python VENV --budget 0.5 \
    --steps reasoning/cycle/helper/stubs/steps.json --root reasoning/cycle/proof_run
(the same with --budget 5)
```
| Predicted before the run | Measured |
|---|---|
| first run stops on the budget after 5 calls (diagnosis + H001's four), before plan_test H002 | "the budget: 0.50 USD spent, budget 0.50 USD (before plan_test on H002)" |
| second run: turns H001, H002, H003, H005 (untestable), H004, H007, H006 (pipeline: `ideas` has no verdict, so before H004.2), H004.2 | the same 8 turns, in that order (`proof_run/cycle/proof_run/INDEX.md`) |
| 26 calls, 2.60 USD, none repeated | 26 calls, 2.60 USD, 0 repeated (`calls.log`) |
| tested 5 of 10 aspects; not tested: data drawn, information (untestable), ideas (awaiting the pipeline), test, sizing | the same (`report.md`) |
Rerun from an empty folder (after the stubs were renamed `*_stub.py`, so pytest does not collect `plan_test.py` and
`read_test.py` as tests): the same files, the journal's `at` and `seconds` apart.
The journal has 31 lines: 26 calls, 1 redo copied, 2 "not run", 2 stops. The logs are empty files (the stubs print
nothing).

## What is untested
- **The real steps** (diagnosis, plan_test, compare, judge, read_test, challenge): built in parallel; the cycle meets
  them only through the contracts. The first real campaign is their joint proof.
- The test id `H.k` and the `untestable` plan kind are this card's proposals (card, "Open"): the real agent steps may
  not accept them yet.
- A refused model call (`SERVICE_REFUSED`) is handled like a failure (exit code passed through); not exercised.
- Hypotheses from the operator (`source: operator`): no folder in the contracts; not read.

# B1221: step 3 is told what a strategy reads from the same place as steps 1 and 2

Session B, 2026-12-21. Branch `b1221-step3-data`, from `origin/ccr-6624e33e-aakrpv` at `55270952bdd` (newer than the
`2f8c9a6fe52` named in the task; nothing in between touches these files). Operator's go, NEXT_STEPS line E38.

## In business terms
- **What was wrong.** The brief (step 1) and the ideas (step 2) are told what a strategy can read by one text,
  `common/data_available.md`: the coin's own bars, its feeds, the other coins of the run's list read together,
  market-wide series. Step 3 (the test plan) had its own words instead: "historical price and volume bars", and a
  refusal "untestable" for "another coin, data not in the coin's own bars or feeds". So an idea written on the run's
  other coins could be refused by step 3 on words the earlier steps no longer used.
- **What changed.** Step 3's prompt now carries the same block as steps 1 and 2 (`{{DATA_PROVIDED}}`, rendered from
  `data_available.md` by `lib.with_common`). "Untestable" now means "data a strategy cannot read (the list above)";
  "missing-components" means "everything is in what a strategy reads, but no component computes it". One place says
  what a strategy reads; four prompts repeat it word for word.
- **What it changes in practice.** Little was being lost: in the 5 market runs (81 ideas planned) step 3 never
  answered "untestable"; it already found the other coins through the catalogue's "Feeds" section, calling them "the
  coin's own data feeds (`other_coins`)". The change removes the risk and the stretch, not a measured loss.

## The change
| File | Change |
|---|---|
| `03_test_plan/helper/system_prompt.md` | the data sentence replaced by `{{DATA_PROVIDED}}` and a pointer to the catalogue's "Feeds" columns; the two refusal lines refer to that list |
| `03_test_plan/helper/make_test_plan.py` | new `system_prompt()`: the prompt rendered by `with_common`, then the references as before (the same order and headers) |
| `03_test_plan/card.md` | the outcomes, the quality criterion and the `004-01` example say "what a strategy reads" (`data_available.md`); the "Open (found 2026-12-21)" note replaced by the rule |
| `03_test_plan/helper/test_make_test_plan.py` | "no placeholder left" now checks the prompt sent (the file has one by design) |
| `common/test_data_text.py` | new test, below |
| `components/helper/system_prompt.md`, `build_component.py` | the builder's data block, the same way (K2 of the night of 2026-12-18; it was on the night branch, not on the working branch) |
| `trading-bot/tests/component_harness.py` | `check_defaults` and `check_new_setting` read the component's own feeds (K5 of the same night; also missing on the working branch). Shared code: the check gets the data the component declares; components without feeds get the same data as before |

`004-01` "altcoins follow bitcoin" stays untestable, for its true reason: it reads one named coin's bars (bitcoin's),
which `data_available.md` lists as not readable.

## Proofs
1. **The prompt, before and after** (step 3's own text, rendered). 2 places differ, 20 lines of diff:
   - before: "The test runs on historical price and volume bars of crypto coins traded on spot exchanges";
     after: "What a strategy can read (the same words the brief and the idea were written with):" + the block steps 1
     and 2 get (2,307 characters, checked equal: `block in step 1` True, `block in step 3` True).
   - before: "untestable: ... another coin, data that is not in the coin's own bars or data feeds"; after: "untestable:
     ... data a strategy cannot read (the list above)"; "missing-components: everything the idea needs is in what a
     strategy reads".
   - The whole prompt sent: 436,545 characters, no `{{` left.
2. **A test that fails before.** `common/test_data_text.py::test_every_step_told_what_a_strategy_reads_gets_the_same_derived_block`:
   the four prompts that say what a strategy reads (steps 1, 2, 3, components) contain the rendered block and no
   placeholder, and the step 3 and components helpers send that rendered prompt. On the original files: fails at
   `03_test_plan` (the block is absent). After: passes.
3. **Tests.** Step 3, common and components: 125, all pass after the one test update above (before it, 1 failed:
   "no placeholder left" read the raw file). The cards' 59 test files (the folders' `test_*.py`, run outputs left
   out): 554 passed, 0 failed, without `night_merge`; `night_merge` alone: 21 passed (20 minutes: its two replays each check out a past commit in full; the first try here ran out of disk on worktrees left by stopped runs, which I removed). The bot's
   built-components tests (they use the harness): 184 passed. Note: `pytest strategy_designer_v2/steps_cards` as
   written in CLAUDE.md walks the 1.8 million tracked run files under `04_backtest/` and did not finish in 30 minutes
   here; the test files were passed by name instead.
4. **A past idea refused or misplanned: none found.** In the 5 market runs' plans (`n1217_market_run`,
   `n1218_leaders_run`, `n1218_mkttrend_run`, `n1218_strongweak_run`, `n1218_together_run`): 81 ideas, 63 plans,
   18 missing-components, 0 untestable. Each of the 18 reasons says the data is in the `other_coins` feed and names
   the measure the catalogue lacked (the bottom third's move, the share of coins that rose, a median...). So no idea
   to replay; no model call spent.

## Not done
- No step 3 run on the new prompt (no idea to replay; the prompt's effect on plans is not measured).
- The night branch's other fixes are not brought over; only K2 and K5, which this task's builder and checks need.

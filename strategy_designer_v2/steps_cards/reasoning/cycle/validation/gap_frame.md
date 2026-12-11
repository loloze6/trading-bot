# The gap frame: the layer measures where the portfolio's falls come from (written before any run, 2026-12-11)

## Purpose
The night of 2026-12-10 (`../../../runs/NIGHT_20261210_REASONING_DIRECTION_RUN.md`, phase D) showed that "the portfolio
earns less than holding in a box" is the wrong gap: the direction it led to (rising calm, long) gave two real and paying
long strategies that **lower** the live portfolio (return at the accepted fall 46.72 % to 45.74 / 45.60 %), because
they fall with what the portfolio already holds. The portfolio is judged on return per unit of fall; a direction makes
it stronger when its strategies earn **when the portfolio loses**, or move apart from it.

The change (session night20261210_layer_gap):
1. **The gap, one measure** (`common/portfolio_gap.md`): the portfolio's loss in points of return, by market state (the
   coin's regime at the previous close) and the side it held, over its deepest falls (each fall one case), and on its
   days of loss; with how much each held strategy moves with the portfolio. Read on all years.
2. The diagnosis set measures it (comparison tool: a `points` measure, a `box` split, a `portfolio_day` split); the
   facts carry a table written by code: the portfolio's gap by market state.
3. A research direction targets that gap: its theme says it looks for strategies that earn in the state where the
   portfolio loses, or that move apart from what it holds (prompts of diagnosis, plan_test, read_test).
4. **The gap size is written by code** (the cycle, from the diagnosis's result and the direction's box), not by the
   model: the ranking no longer falls back to the id when a direction names a box.
5. run_brief: called again with the same theme (or source) on a run that already has its brief, it resumes with it
   (the theme recorded in the run's journal), no new step 1 call.

## Expected outcomes (each checked after the build; which happened is written below)
| # | Check | Expected |
|---|---|---|
| E1 | The comparison tool, the existing specifications | unchanged results: the existing tests pass; the new measure and splits are additions only |
| E2 | The new facts on the live portfolio (`falls_by_box`, all years) | the cells' points over a fall sum to the fall's loss from the portfolio's parts (within rounding); the deepest falls are mostly carried by the **long** side (the portfolio is long-heavy: STRATEGY_TRAITS_RUN, the night's step back) |
| E3 | The gap by market state (code) | a non-empty table: each state's loss in points over the deepest falls, the falls it lost in (of 5), its loss on the days of loss; "rising calm" is **not** the largest loss state over the falls (if it were, the night's direction would have been right on the gap and the frame wrong) |
| E4 | A direction with a box | `gap_points` is a number written by code = the portfolio's loss in that state over its deepest falls; ranking by it, no "size not measured" |
| E5 | A direction without a box | "size not measured", listed after the measured ones (the rule unchanged) |
| E6 | run_brief, same theme twice on one run (tiny case, step 1 stubbed) | the second call makes no step 1 call and resumes with the first brief; a different theme writes a new brief |
| E7 | Tests: `reasoning`, `orchestration/run_brief`, `common/test_pinned.py` | all pass |
Not run here: a campaign (the designer runs a short one on the branch).

## Results
(written after the build)

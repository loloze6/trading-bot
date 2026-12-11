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
(written after the build, 2026-12-11; live portfolio v8, all years, `compare.py` on the venv)

| # | Happened? | Numbers |
|---|---|---|
| E1 | **yes** | the third campaign's `gap_by_coin_regime_and_side` rerun: tables and checks identical to its stored result; the 50 comparison tests pass |
| E2 | **yes** | the 5 deepest falls (17.24, 13.39, 12.51, 12.47, 12.33 %): their cells sum to −18.23, −13.96, −12.88, −13.06, −12.71 points; by side over the 5: long −71.12, flat −3.75, short +4.02 points: the falls are the longs' |
| E3 | **no: my expectation was wrong** | "rising calm" **is** the largest loss state: 24.11 points, lost in 5 of 5 falls, long −22.63. The night's direction named the right state and the **wrong side**: long strategies there fall with the longs held. Hence the gap size counts the sides other than the direction's own (`common/portfolio_gap.md`): rising calm, short 24.38 points; rising calm, long 1.49 |
| E4 | **yes** | `gap_points` written by code in `cycle.write_direction` from `diagnosis/C_run/facts.json`; test `test_a_supported_hypothesis_ends_in_a_ranked_direction` (59.8, rank 1, the gap sentence in the theme) |
| E5 | **yes** | no box: `None`, ranked after ("size not measured"); `test_portfolio_gap.py` |
| E6 | **yes** | tiny case, step 1 stubbed, the real journal: before the fix, the same theme twice: 2 step 1 calls, briefs 131 and 132; after: 1 call, 131 both times; another theme: its own brief; `test_the_same_theme_resumes_with_its_brief` |
| E7 | **yes** | 207 passed (`reasoning`, `orchestration/run_brief`, `common/test_pinned.py`, `common/test_portfolio_gap.py`) |

The portfolio's gap by market state (live v8, the 5 deepest falls, points of return; the diagnosis's facts open with it):

| market state | loss over the deepest falls (points) | falls lost in | points by side held | points on days of loss |
|---|---|---|---|---|
| rising calm | 24.11 | 5 of 5 | flat -1.75, long -22.63, short +0.26 | -100.09 |
| choppy calm | 17.52 | 3 of 5 | flat -0.25, long -17.57, short +0.31 | -146.88 |
| unknown | 15.12 | 3 of 5 | flat -0.95, long -14.06, short -0.11 | -212.59 |
| falling calm | 6.49 | 2 of 5 | flat -0.93, long -8.27, short +2.71 | -111.30 |
| rising agitated | 4.13 | 2 of 5 | flat -0.01, long -4.16, short +0.04 | -116.07 |
| choppy agitated | 3.38 | 2 of 5 | flat -0.04, long -4.00, short +0.66 | -34.36 |
| falling agitated | 0.09 | 1 of 5 | flat +0.18, long -0.43, short +0.16 | -40.19 |

Reading: the portfolio's falls start while the coins are still labelled rising or choppy calm (the label is the
previous close's), and are carried by its long positions. A direction that strengthens it looks for strategies that
earn in those states when the longs lose (another side, or staying out), or that move apart from the long-heavy book
(`strategies_with_portfolio`: 001-01 0.82, 018-05 0.74 correlation with the portfolio). Not run: a campaign (the designer's).

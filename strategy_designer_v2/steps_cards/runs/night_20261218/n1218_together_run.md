# n1218_together_run: ideas that read the other coins of the run's list (night of 2026-12-18)

Branch `n1218_together_run` (from `night20261218-market-raw`, head `c673519fdb5`). Run: `run_brief --theme ... --data-use 2 --budget 20`, no box, no need.
Theme: `themes/together.theme.txt`. Times UTC. The run is **stopped, not finished**: the usage limit refused a model call of the
components step at 07:30 (loop stop line: "not run: the model service refused a call (the components step; resume the loop later)").
Per the orchestrator (10:49), the loop was **not** restarted; the operator decides whether it resumes.

## The brief (quoted from `01_brief/briefs/133_broad-moves-revert-lone-moves-continue.md`)
> When most of the run's coins move the same way on a bar or over a few bars, a single coin's share of that move tends to be partly given back over the following bars. When a coin makes a move of similar size while the other coins are split, or mostly moving the other way, its move tends to carry on instead. The behaviour sits in the contrast: what follows a coin's move depends on how many coins moved with it, not only on how far it moved.

Only one brief was written (the resumed calls reused it). Instruments: the run's 12 drawn coins (LTC, TRX, XMR, LDO, GRT, DOGE, INJ, AVAX, CRV, AAVE, NEAR, BCH).

## Counts
| What | Count |
|---|---|
| Ideas written (step 2) | 4 (133-01 to 133-04) |
| Ideas run (loop turns) | 7 (4 + 3 follow-ups from step 7) |
| Ideas that read the other coins | 7 of 7 (every idea's situation is "how many coins moved with it"; outcome always the coin's own next 5-day move; none "relative to the other coins") |
| Reached a plan and a backtest (step 3 plan, step 4 ran) | 2: 133-03, 133-03.c2 (their plans use `CoinsMovingTogetherComponent`, which reads the other coins; step 4 ran on the 12 coins) |
| Step 3 "missing-components" | 5: 133-01, 133-02, 133-04, 133-03.c1, 133-03.c2.c1 |
| Step 3 "untestable" | 0 |
| Step 5 verdicts | 133-03: no effect (-0.50); 133-03.c2: no effect (+0.68); the other 5: none (not backtested) |
| Step 6 | 133-03 and 133-03.c2: not profitable enough (failed Sharpe minus holding's, and Calmar for 133-03) |
| Real and paying | **0** |
| Unseen-dates test | none run (nothing confirmed and profitable) |
| Judged | no (no need given) |

No box, common record folder or id of a paying idea exists: none was real and paying.

## Components built (the run's own)
All variants of one component, `OtherCoinsFallShareComponent` (share of the run's coins that rose or fell over N bars; parameters `coins` others/all, `form` share/centred/net, `side` up/down, `period`):
- 133-01: built, period 3 (06:33, attempt 1, 0.10 USD) after the fix below.
- 133-02: built variant coins all / centred / up (06:53, 1.18 USD).
- 133-04: exists (reused, 06:53).
- 133-03.c1: built variant others / net / up / period 3 (07:30, 0.26 USD).
- Not committed to master; on this branch only (standing go of 2026-11-17). Their builds: `components/builds/OtherCoinsFallShareComponent/`.
- Note: `CoinsMovingTogetherComponent` was also modified by a cut-short build (usage-limit stop, "undone" per the journal) and left dirty in the working tree; I stashed those two files (`git stash list`, "leftover of the cut-short CoinsMovingTogether build") and did not commit them.

## Money
Spent (loop's own total): **5.01 USD of 20; 14.99 left.** Journals by step (USD):
step 1 brief 0.61, step 2 ideas 0.14, step 3 plans 0.67, step 4 backtest 0.00 (no model), step 5 verdict 0.42, step 6 0.00, step 7: 7.g 0.41 + 7.c 0.85, components: first failed build 1.42, cut-short builds 1.69 (two stops), build 133-01 0.10, build 133-02 1.18, 133-04 reuse line 1.09 (journal line carries the earlier build's cost), build 133-03.c1 0.26 (the components lines overlap, so they do not add up to the loop's total; use the loop's 5.01).

## Failures and what the new layer got wrong
1. **The catalogue lacked the theme's main quantity**: "share of the run's coins that rose or fell over N bars". Only `CoinsMovingTogetherComponent` (average of one-bar breadth), `MarketMoveComponent`, `CoinRankAmongCoinsComponent` existed. So 5 of 7 ideas stopped at step 3 "missing-components" (message sent to the parent at 05:55).
2. **The first build (133-01) was refused 3 times by a broken test**, not by the component: `tests/test_aux_feed_agg_last_resample.py::test_agg_last_feed_forward_fills_when_no_reading_falls_in_the_candle` (session B's change D7; 1.42 USD, 40 min lost). The orchestrator's fix, commit `f97d28d80c5` (two test files, no code), was cherry-picked as `4e4dbc92923`; the 2 test files pass (30 tests). The wish's index line was removed and a journal line "cannot build withdrawn..." added (commit `9256e686f9d`). The first build after the restart passed on attempt 1.
3. **Usage-limit stops**: about 03:37 (a build cut short and undone, twice) and 07:30 (components step refused a call). Container restarted once at ~05:48; the run was restarted twice (same brief, no second brief written).
4. Before the restart, one run process died when its shell ended (I had started it with `&`); fixed by restarting it as a normal background task.
5. After the fix, the loop built components for 133-01, 133-02, 133-03.c1 and reused one for 133-04, but stopped at the refused call before re-running those ideas: **the unblocked ideas have not been tested yet.**

## Unfinished
133-01, 133-02, 133-04, 133-03.c1 (components now built, plans and backtests not run) and the candidate 133-03.c2.c1. Resuming the loop would run them.

## Reading (five lines)
1. The new layer works end to end: ideas reading the other coins are written, planned with a component that reads them, and backtested on the coin's own next move.
2. The two ideas backtested (a lone rise continues) have no effect: step 5 gave -0.50 and +0.68; neither pays. That is two ideas of one side only.
3. Most of the run's turns were lost not to the layer but to a missing quantity (a share of coins) and then a broken older test; both are now fixed, and the quantity exists.
4. The ideas that matter most for the theme (a broad fall, a broad rise) are exactly the ones not yet tested: the result is "not yet known", not "nothing".
5. I recommend resuming the loop for these 5 ideas (about 15 USD left) before judging the theme.

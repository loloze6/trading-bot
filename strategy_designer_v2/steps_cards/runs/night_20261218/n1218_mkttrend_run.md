# n1218_mkttrend_run: the market's own trend read (2026-12-18)

Run `n1218_mkttrend_run`, branch `n1218_mkttrend_run` (from `night20261218-market-raw` at `c673519fdb5`). Data use 2, budget 20 USD, no target box, no need ("the ideas are not judged"). Theme: `runs/night_20261218/themes/mkttrend.theme.txt`. Times UTC.

## Counts (lead)
- **Ideas written: 16 in the table; 11 tested to the end (steps 3 to 6); 5 stopped at step 3 "missing components".**
- **Ideas that really read the other coins: 11 of 11 tested** (their plans use the market components, 23 plan files name them; all outcomes are the coin's own next move). No price-only idea.
- Step 5: 4 no effect, 6 inconclusive, 1 mismatch, 0 real.
- Step 6: 11 not profitable enough, 0 profitable.
- **Real and paying: none.**
- Components: 1 wish asked (three-day return rank among coins, 133-03): "cannot build" (it needs other coins' data; first attempt). 0 built.
- Spent 16.87 of 20 USD; 3.13 left. 15 candidates remain in the queue (`orchestration/loop/n1218_mkttrend_run/queue.md`).

## The brief (quoted, `01_brief/briefs/133_laggards-catch-broad-market-moves.md`)
"When most coins of a market have moved together the same way over the last few days, a coin that has not yet followed tends to close part of that gap over the next days, moving in the market's direction. It closes the gap by moving itself, not by the market coming back to it." Reason: a broad move reaches coins at different speeds (market makers first, basket/rotation buyers later). Wrong if the lagging coin shows no tendency to follow, keeps diverging, or the gap closes only because the market reverses. Two later briefs came from step 7 discoveries: 134 (agitated uptrend, market push carries) and 135 (agitated uptrend, broad moves carry both ways).

## Tested ideas (id, idea, step 5, step 6; no box assigned: untargeted run; no common record: none was real and paying)
| Id | One line | Step 5 | Step 6 |
|---|---|---|---|
| 133-01 | laggard catches a broad rise | no effect (-0.91) | not profitable (Calmar) |
| 133-02 | laggard catches a broad fall | inconclusive (+1.97) | not profitable (5 checks) |
| 133-01.c1 | coins follow broad common moves | no effect (-0.47) | not profitable (4) |
| 133-01.c2 | laggard rises in an agitated uptrend | mismatch | not profitable (Calmar) |
| 133-01.c3 | broad falls keep going | no effect (-0.02) | not profitable (5) |
| 133-01.c1.c1 | broad rises carry on | inconclusive (+1.08) | not profitable (2) |
| 133-01.c1.c1.b1 | the same, wider | no effect (+0.41) | not profitable (2) |
| 133-01.c1.c1.g1 | rising market: broad move carries | inconclusive (+1.64) | not profitable (2) |
| 133-01.c1.c1.g1.b1 | broad move carries more coins | inconclusive (+1.64) | not profitable (2) |
| 133-01.c1.c1.g1.b1.b1 | laggards follow broad market moves | inconclusive (+1.50) | not profitable (2) |
| 133-01.c1.c1.g1.b1.b1.b1 | laggards follow more coins | inconclusive (+1.86) | not profitable (2) |
Stopped at step 3 "missing components": 133-03, 133-04 (rank of a coin's return among the other coins), 134-01, 134-02, 133-01.c2.g1 (breadth, share of coins up; graded by breadth).
Unfinished: 133-01.c1.c1.g2 (step 5's call was refused by the usage limit; to be retried).

## USD by step (table of the 11 tested ideas: 15.12) and steps 1/2
Step 3 plans 1.60; step 5 verdicts 2.28; step 7 lines: 7.g 4.18, 7.b 2.90, 7.c 4.16 (step 7 is 11.2 of the total, the main cost); step 4 and 6: 0. Steps 1+2 for the three briefs: 1.58 (0.51+0.52+0.54 and 0.04 each). Components: 0.05. Total counted by the loop: 16.87.

## Failures
- Usage limit refused a model call twice: 03:41 (the components step, spent 8.42) and 07:17 (step 5 of 133-01.c1.c1.g2, spent 16.87). The run was resumed once at 05:49 with the same brief (no second brief written).
- Defect in the branch (session B's, not mine): D7 broke `tests/test_aux_feed_agg_last_resample.py::test_agg_last_feed_forward_fills_when_no_reading_falls_in_the_candle`, which the components step runs as a check, so every component build would fail. Orchestrator's instruction: cherry-picked `f97d28d80c5` (tests only), 30 passed, pushed. Wishes re-opened: none (the only wish, 133-03's, was refused for needing other coins' data on its first attempt, not for that test). The loop was stopped cleanly after an idea's step 6 and restarted at about 06:00; **no component build was asked after the restart, so the first build after the fix has not been checked.**
- The loop was not restarted after the 07:17 stop (orchestrator, 10:49: the operator decides).

## What the new layer got wrong / limits seen
- Brief 133 and its ideas read the other coins as asked; the outcome is always the coin's own next move. Step 3 never answered "untestable"; step 1 never "not researchable".
- 5 of 16 ideas (31%) stopped at "missing components": the catalogue has the market's move and "coin against the market", but not a coin's rank among the other coins on a chosen period, nor the share of coins that are up. The only wish asked was answered "cannot build" because the component needs the other coins' raw data (`other_close_k`); the components step treats that as outside what it can build.
- Step 7 followed the same neighbourhood (broad move carries / laggards follow) for 11 ideas: the run stayed on its subject, but with variations of one idea rather than new reads.

## Reading, five lines
1. The new layer works end to end: the ideas read the other coins, step 4 ran 11 backtests on them, nothing failed on the new data.
2. The idea tested does not pay: 0 of 11 passed step 6; step 5 never said real (6 inconclusive up to +1.86, the best is still short).
3. Inconclusive verdicts cluster on "broad rises carry on / laggards follow" (+1.5 to +1.9): a faint effect worth a second look with another brief, not a result.
4. The limit is the catalogue: ranks and breadth across coins cannot be built by the components step because they need raw other-coin data; building them is the next unblock.
5. Next aspects not measured: the regime (the run was untargeted), the horizon (all 1d), and the cross-coin rank and breadth reads.

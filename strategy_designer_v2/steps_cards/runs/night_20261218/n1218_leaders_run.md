# n1218_leaders_run: leaders and laggards (2026-12-18, written 10:50 UTC; run NOT finished)

Theme: `themes/leaders.theme.txt`. Brief 133 `laggard-follows-or-stays-behind` (step 1, 1.04 USD, quoted: "When the coins that have moved most in the market have made a large move together over the past days and one coin has barely moved, does that laggard then move the same way and close part of the gap, or does it stay behind and keep lagging? The question holds for rises and for falls."). Discovery brief 134 `agitated-market-broad-rally-carries` (from 133-03.c2).

## Counts
- Ideas written 9 (4 of brief 133, 2 step-7.c follow-ups, 3 of brief 134). All 9 read the other coins; outcome is the coin's own next move in all.
- Step 3: plan 2, "missing components" 7. Backtested (step 4): 2 (133-03, 133-03.c2).
- Step 5: 133-03 "no effect (+0.26)"; 133-03.c2 "mismatch". Step 6: both "not profitable enough". Real and paying: 0. Judge: not run (no need).
- 133-03's plan used `CoinBehindLeadersComponent` (reads the other coins) and step 4 ran.

## Components
- 7 ideas stopped at step 3: they need the leaders' own move (or fallers', or the others' rise share) as a condition; only the gap component existed.
- First components call (03:37 UTC) refused by the usage limit. The loop will not call it again without a turn between, so it stopped "no candidate left" (05:50, 05:59). I called `components/helper/build_component.py --runs n1218_leaders_run` by hand.
- Built: `LeadersMoveComponent` = new setting `base: "none"` on `CoinBehindLeadersComponent` (default unchanged), record `components/builds/LeadersMoveComponent/`. Committed on this branch. 8 wishes still open (CoinAheadOfFallersComponent, FallersMoveComponent, FallingLeadersGapComponent, CoinAboveFallersComponent, OtherCoinsMoveInCoinSwingsComponent, OtherCoinsRiseShareComponent, OtherCoinsRiseInCoinSwingsComponent). Then the weekly limit (resets 8:00 UTC per message) refused the next call.
- A first by-hand build was killed mid-way (orchestrator's message about the test broken by D7); its partial edits were reverted with git checkout. I took `f97d28d80c5` (cherry-pick `0fe25c8cf92`; tests/test_aux_feed_agg_last_resample.py + test_aux_feed_fill.py: 30 passed). No "cannot build" answer existed for this run (the limit cut the first call before any answer), so no wish was re-opened or journal line added.

## USD by step (loop spent 3.42 before components; components by hand about 0.5 more)
step 1 1.04, step 2 0.08, step 3 0.99, step 5 0.43, step 7 0.89 (7.g 0.43, 7.c 0.46), step 4/6 0, components first-call part and by-hand about 0.5. Budget 20: about 16 left. Not run again (orchestrator: the operator decides).

## Failures / what the layer got wrong
- Loop does not call the components step again after a call refused by the limit (no turn between) -> stops "no candidate left" with open wishes. Needed a by-hand call.
- Built-in tests of a build can be broken by the base branch (D7); fixed by f97d28d80c5.
- Mostly "missing components": the market-reading set lacks the leaders' own move and conditional pieces; a regime rule cannot add two components.

## Reading
1. The other-coins layer works for ideas (brief and ideas read other coins, outcome is own move).
2. 2 of 9 ideas could be tested; both failed step 5/6 (no effect, mismatch): no evidence yet either way.
3. The blocker is components, not the theory: 8 wishes open, 1 built.
4. Resume would need the operator's go: build the 8 wishes, then the loop tests ideas 133-01, -02, -04, 133-03.c1, 134-01..03.
5. Leaders-gap alone (133-03) shows no effect on the coin's next 5 days.

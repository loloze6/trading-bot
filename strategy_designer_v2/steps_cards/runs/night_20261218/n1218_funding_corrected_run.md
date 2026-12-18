# n1218_funding_corrected_run (night 2026-12-18)

Stopped by the usage limit (10:40 UTC reset, the orchestrator said not to restart). Not stopped by budget: 5.65 USD spent of 20, 14.35 left. Loop not restarted.

## Brief (quoted)
Brief 133, `crowded-funding-positioning-unwinds`: "When the perpetual future's funding rises well above its own usual level, the crowd holding the coin through leverage is unusually long and keen. Over the following days the coin's own price tends to do worse than usual. When funding falls well below its usual level, or turns deeply negative, the crowd is unusually short, and the coin tends to do better than usual. The claim is reversal: crowded positioning unwinds rather than persists." Outcome: the coin's own next move. 5 ideas. Data use 2: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC, 1d bars. Discovery brief 134 (choppy-wide-day-close-reversal, 2 ideas) written, not run.

## Counts
- 10 ideas reached step 3: 4 stopped there "missing components" (133-01, 133-02, 133-05.g1, 133-05.g2); 5 ran to a step 5 and 6 verdict (133-03, 133-04, 133-05, 133-05.g3, 133-05.g3.d1); 1 (133-05.g3.d2) was backtested and its step 5 was refused. The run table has the 9 finished rows.
- Really read the series (FundingRateComponent in the plan): 3 of 6 backtested (133-03, 133-04, 133-05). The other 3 (g3, g3.d1, g3.d2) are price-only, born from step 7.g after the funding-vs-own-norm wishes could not be built.
- Step 5: confirmed 1 (133-05.g3, +3.26, price-only); no effect 4 (133-03 -0.66, 133-04 -0.23, 133-05 +0.58, g3.d1 -0.36); not given 1 (133-05.g3.d2: model refused, to be retried).
- Step 6: 5 of 5 judged not profitable enough. Real and paying: none. Real and paying book / common record folder: none.
- Outcome tested is the coin's own next move in every plan read.

## Years covered
Windows research_2016 (32 four-month windows). Funding files start 2020-01 (ADA example), so the funding-reading ideas ran 8 to 19 of 32 windows per coin (e.g. LTC 19/32, ALGO 17-18/32) and the rest "dates not fetched". Price-only ideas ran LTC 32/32 (others fewer, "left out by the data use"). Per-idea numbers: `04_backtest/n1218_funding_corrected_run/backtests/INDEX.md`.

## Components built
None (no build record). 4 wishes unanswered: 133-01, 133-02 (funding minus its own 90-day mean; the plan notes no component gives it), 133-05.g1, g2. No index line removed (none failed on test_built_components NameError).

## The two engine fixes (orchestrator's instruction 07:10 UTC)
Cherry-picked on this branch after the loop had stopped: 978e01af341 -> 34529cc9eb4, f047643c781 -> bd96a61ced7. Proof from trading-bot/: tests/test_regime_veto_history.py + tests/test_built_components.py: 179 passed.
**Records to retest: 0.** Only 133-05.g3.d2 has a veto; it is `identity` (no transform with a window). Its standardise is in the strategy, not the veto. Note: the three funding-reading runs and g3/d1 ran before the fixes but have no veto. d2's step 5 is the pending step.
Order caveat: the cherry-picks were applied late (after the loop stopped, not before it finished its ideas); the run was not restarted.

## USD by step (9 ideas, 79.6 min)
step3_plan 0.91; step5_verdict 0.97; step7.g 1.64; step7.d 0.54; step7.c 1.58; others 0.00. Total 5.65. Step 4: 62.1 min of backtest.

## Failures
Model service refused at step 5 of 133-05.g3.d2 (usage limit). The earlier launch stopped about 03:36 for the same reason; the container was reset and the run restarted at 05:50 from the brief (no second brief; one funding brief 133).
Missing components 4 of 9 ideas (first-step answer for funding "vs its own past" ideas).

## What the series' mechanism got wrong
Nothing wrong with the feed: FundingRateComponent read it. The raw funding level alone (133-03/04/05) showed no effect; the comparison with the coin's own past (the brief's stated reading) could not be built (4 wishes), so the brief's main claim was never tested.

## Reading
1. Funding as a level does not predict the coin's next move here (effects -0.66, -0.23, +0.58: none confirmed).
2. The brief's real claim, funding against its own norm, is untested: 4 "missing components"; one build (funding minus its rolling mean) would test it.
3. The only confirmed idea is price-only, and fails step 6 on Calmar alone.
4. The series covers 2020 onwards, so about half the windows; weak power.
5. 14.35 USD left; resume after the operator decides, d2 first.

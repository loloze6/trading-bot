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

---

# Resumption 2026-12-21 (the operator's decision of 2026-12-21: A41 "some", 25 USD more; total budget 30.65 USD)

Stopped: **budget reached (31.20 of 30.65 USD)**, the loop's own stop line (an idea already started is finished). Branch brought onto today's code (15e3bdc3355) before; resumed on venv /home/user/venv (pandas 2.3.3).

## What happened, in order
1. Wishes before resuming: the 4 had no index line (the first run stopped before the components step answered them), so **nothing was withdrawn** in step 3.
2. The loop's first components call (2.68 USD) answered the 4 funding wishes "cannot build: no answer passed the checks after 3 attempts". Every attempt failed one check: "a value on every bar once warm", on OCEANUSD (524 bars) and STORJUSD (91 bars), whose funding inputs are missing. A fault of the harness, not the formulas. Reported to the designer, who fixed it (1f4014f7857, cherry-picked here as 665d97bf677; tests/test_harness_input_gaps.py and tests/test_built_components.py: 187 passed).
3. At the designer's order the loop was stopped (killed mid-idea on 133-05.g3.d3.b1, resumed afterwards by the loop's own rule); the 4 index lines were withdrawn after the fix was on the branch, one journal line each ("cannot build withdrawn: the harness required a value on bars whose funding input is missing; fixed by 1f4014f7857 (designer, 2026-12-21)"). Components step called by hand (the loop would only have called it at turn 21): 133-01 **built** (`FundingRateComponent`, settings base_period 90, period 1), 133-02 **exists** (same class, base 90, scale bp), 133-05.g1 **built** (base 60, scale std, exclude_current 0), 133-05.g2 **cannot build** again (its abs-form z-score failed a check; not looked into; one build was cut short by a 30-minute task limit, undone by the step, and asked again). Build record: components/builds/FundingRateComponent/answer.md, commit 3378f6c0367.
4. The loop resumed: 133-05.g3.d3.b1 finished, then the 3 unblocked funding ideas, then 3 more of the g3 line, then stopped on the budget.

## Counts (this resumption)
- Ideas tested: 10 (turns 11 to 19, plus 133-05.g3.d2 resumed). Step 5 and 6 verdicts on 9; 133-05.g3.d2 still "no verdict" (resumed, its step 5 not run again: entry condition shows none; to retry).
- Reading the funding against its own past: **3** (133-01, 133-02, 133-05.g1); 133-05.g2 still blocked.
- Step 5: confirmed **0**; inconclusive 3 (g3.d3 +1.95, g3.d3.b1 +1.82, e2 +0.39); no effect 6 (133-01 -1.34, 133-02 -0.02, 133-05.g1 -0.09, b1.b1 -1.89, e1 +0.19, e2.b1 +0.13).
- Step 6: profitable enough 3 (g3.d3, g3.d3.b1, g3.d3.b1.b1), none of them confirmed real; not profitable enough 6 (the 3 funding ideas among them).
- **Real and paying: none.** Common record folder: none.
- Run total now: 16 ideas in the table, 31.20 USD by the loop's count (the table's 19.39 USD is the ideas only; components calls, 3.14 USD, and the briefs' steps are outside it).
- Discovery briefs the loop wrote on its own: 134 (before), 141, 142 (the loop's rule, "Discoveries become briefs"); no brief was written by hand.

## Years covered
Windows research_2016, 32 four-month windows. The three funding-against-its-past ideas ran 17 to 18 of 32 windows per coin (the funding files start in 2020); the rest "dates not fetched". Price-only ideas ran more.

## USD by step (whole run, 16 ideas, table)
step3_plan 4.50; step5_verdict 2.62; step7.g 4.64; step7.c 4.09; step7.e 1.64; step7.b 1.35; step7.d 0.54; backtest, step 6, charts 0.00; components calls: 2.68 + 0.46 + the by-hand call.

## Failures
Components "cannot build" (harness fault, fixed); a build cut short by a task time limit (undone by the step); 133-05.g2 cannot build; 133-05.g3.d2 no step 5 verdict.

## Reading (five lines)
1. Funding against its own past (90-day and 60-day norm) shows no effect on the coin's next move: -1.34, -0.02, -0.09. The brief's real claim is now tested, and is not supported on 2020 onwards.
2. Together with the raw level (-0.66, -0.23, +0.58), none of the 6 funding-reading ideas is real: the funding brief gives no idea that pays.
3. The 3 books that pay (g3.d3 line, price-only, uptrend) are inconclusive or no effect at step 5: not real.
4. The funding files cover about half the windows, so power is weak; 133-05.g2 (extreme either way) stays untested.
5. Next one change: put the money on a brief other than funding (funding is exhausted) or retry 133-05.g2 and d2's step 5 by hand.

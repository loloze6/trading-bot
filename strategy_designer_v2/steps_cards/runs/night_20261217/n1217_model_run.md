# n1217_model_run: results (theme "model", data use 2)

Stopped: budget reached (42.37 of 42.00 USD), 2026-12-18 02:33 UTC. Two usage-limit stops on the way (04:03 UTC on 12-17, step 3 of 133-03.g1; 00:31 UTC on 12-18, step 5 of 138-01.e1.e2); each idea was run again after the reset and finished. No ideas cut by the stops in the end.

## The brief (quoted; one brief, reused at every resume, none written on resume)
133_rolling-autocorrelation-sign-persists, from the theme: "This research looks for ideas whose method is a statistical model: parameters fitted on past data inside the calculation (a correlation, a regression), fitted again as time passes with only the data known at each bar. ... Any regime, any side, daily or hourly bars." Its theory: a rolling fit of each return on the previous one has a sign that persists, so the bet is the last move's direction times the coefficient's sign. Coins: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC. Daily bars. Later briefs came from step 7.g discoveries (134 to 139).

## Counts
| What | Count |
|---|---|
| Ideas tested (rows in the table) | 30 |
| Step 5: confirmed / inconclusive / no effect | 9 / 15 / 6 |
| Step 6: profitable enough / not profitable enough | 9 / 21 |
| Real and paying (confirmed AND profitable enough) | 5 |
| Judged against the need | none (the run serves no need) |
| Unseen-dates test | not run (no idea met its entry condition) |

## Real and paying (all long, daily, choppy or rising; 12 coins)
Common record folder: `04_backtest/n1217_model_run/common/backtests/<id>`; register key `n1217_model_run__<id>` (kind: paying). Boxes: from the idea headers (regime and side); not checked against a box list.

| Id | One line | Box | Step 5 |
|---|---|---|---|
| 135-01_rising-market-shock-next-rise | rising market: the bigger last day's absolute move vs its 20-day swing, the bigger the next-day rise | rising, long | +2.55 |
| 136-01.g1.e2_convex-scaled-fall-rebound | choppy agitated: next-two-day rebound grows faster than the fall (convex in the fall measured in 20-day swings) | choppy agitated, long | +2.11 |
| 138-02_choppy-heavy-volume-fall-rebound | choppy: down days on heavy volume (vs 20-day mean) rebound more over two days | choppy, long | +3.83 |
| 138-01.e1.e1_choppy-volume-graded-fall-rebound | choppy: rebound after a down day graded by the day's volume vs its average | choppy, long | +3.21 |
| 136-01.d1.b1_choppy-agitated-rebound-more-coins | choppy agitated: deeper one-day fall in swing units, bigger two-day rise (more coins) | choppy agitated, long | +2.04 |

Not counted as real and paying: 4 ideas profitable at step 6 but not confirmed (136-01.g1, 138-01, 138-01.e1, 136-01.g1.b1: inconclusive or no effect), and 4 confirmed but not profitable (e.g. 134-01, 136-01, 133-03.g1.b1, 138-01.e1.e2).

## Components built
1 wish answered (1.15 USD): `components/builds/AutocorrelationWeightedScaledReversalComponent` (answer.md). Not merged; merging is the operator's go.

## USD by step (run_idea table: 34.10 USD; the rest of the 42.37 is brief/discovery/components work outside the table)
step 3 plan 6.66; step 5 verdict 5.90; step 7.g 9.21; 7.b 5.30; 7.c 2.65; 7.e 2.48; 7.d 1.90; steps 4, 6, charts, similarity check, common record, portfolio update 0.00. Time: 506.7 minutes (step 4 backtests 312, common records 91).

## Failures and cuts
Two model-service refusals (usage limit), both resumed without loss. No step failed repeatedly. Several 7.g discoveries were "already indexed" as existing briefs (no new ideas); the last proposals (134-02.b2 children) were duplicates and not run when the budget ended.

## Reading
1. The original brief (a fitted autocorrelation's sign persists) found nothing: 133-01, 133-02, 133-03 and their children read no effect or inconclusive and never paid.
2. All 5 paying books are one family: long after a one-day fall (or shock) in a choppy or rising market, graded by size or volume. Variants of one effect, not five independent finds.
3. Their statistical-model content is thin (a 20-day swing scale or volume ratio, not a fitted regression): the theme's method was largely left by the search for this family.
4. Nothing was judged against the need; whether these books add yearly return at the accepted worst fall is untested, and their overlap with each other is unmeasured beyond the register's similarity check.
5. Next aspect to test: the paying family against the portfolio on unseen dates, before more variants of it.

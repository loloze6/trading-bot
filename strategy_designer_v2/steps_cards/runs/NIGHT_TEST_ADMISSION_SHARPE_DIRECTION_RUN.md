# Two amendments tested out of sample: admission by the Sharpe condition, and the direction read on recent windows (night of 2026-12-03; written before the measure)

**The operator (2026-12-03):** "if you identify a change, launch a session to test it with the amendment". Asked of a
night session by the designer's session, from the loop-aim night's findings (`NIGHT_LOOP_AIM_RUN.md`). TEST ONLY:
each amendment is an **option whose default is today's rule**; nothing is adopted (the operator decides). No model
call, no backtest; finished records only (the common records on the 25 portfolio coins, the versions, the register);
nothing in `trading-bot/`, no new version in `combine/portfolios/` (test portfolios are written under this run's
folder), the final coins never read, the sealed holdout never opened. Scripts and outputs:
`night_test_admission_sharpe_direction/`, pinned venv `/home/user/venv`, branch `night-test-admission-sharpe-direction`.

## Purpose
1. **Admission by the Sharpe condition** (the loop-aim proposal). Does a candidate that passes rules 1 to 4 and must
   also raise the portfolio's Sharpe give a better portfolio **on data not used to choose**? And is it different from
   the admission-gain night's finding (`NIGHT_ADMISSION_GAIN_RUN.md`, branch `night-measure-admission-gain`: a gain
   test chosen on windows 1-18 did worse on 19-32 in both versions, 3 to 6 of 14 windows)?
2. **The direction read on recent windows** (the loop-aim finding: a box's money left flips between halves, mostly the
   2016-2021 bull drift, and its order does not predict which box's candidates help, rho +0.14 over 8 boxes). Does the
   money left read on the most recent windows only predict better, out of sample, which box's candidates help? Which
   box would the loop target first under each rule?

## The words (business definition first)
**Amendment 1, "it raises the portfolio's Sharpe" (option `fit`, default off).**
- *In plain words:* a strategy enters only if it makes the portfolio better per unit of risk. What it earns per unit
  of its own risk (its Sharpe) must exceed the part of it the portfolio already has (its correlation with the
  portfolio) times what the portfolio earns per unit of risk (the portfolio's Sharpe). This is the textbook condition
  for a small addition to raise a portfolio's Sharpe; one formula, no free number.
- *The portfolio of the others:* the other strategies of the set, at rule 5's weights recomputed on that set
  (1 / the count of the most crowded box), their daily return by rule 6.
- *Its Sharpe and its correlation:* its daily return on its common record (the mean over its coins of that day, its
  weight 1), and the others' portfolio's daily return, both on the days both have a return; Sharpe = mean / standard
  deviation x sqrt(365), as `combine.stats`. *Its margin* = its Sharpe - correlation x the others' Sharpe.
- *The order of admission, one rule, no order effect:* the condition is read **after** rules 1 to 4 (rule 4 keeps its
  brief order, as today); then on the set they admit, every member's margin is read against the portfolio of the
  others; if any is at or under 0, **the one with the lowest margin** is refused (a tie by key), and the margins are
  read again on the set left; repeat until every member passes. The result is a set in which **every** strategy raises
  the Sharpe of the portfolio of the others; it depends on the set, not on any order of the strategies. A strategy
  refused here does not give its place to one rule 4 turned away as related to it (the simplest form; said so).
- *Weights:* rule 5 on the set left.
**Amendment 2, "the direction read on the recent windows" (option `recent`, default: every window).**
- *In plain words:* a box is worth searching when there was money to take there **lately** and the portfolio did not
  take it. Need and supply are read exactly as today (`common/direction.md`), on the most recent windows only.
- *How many windows, one rule:* **the most recent half of the windows the version has** (rounded down): 16 of 32 today
  (windows 17-32), 9 of 18 at the time split's cut (windows 10-18). Why: it is the time tests' own unit (halves); it
  keeps half the data, so the need of a box is still read over several market phases (about 5 years today), and it
  scales as windows are added (a fixed count would keep shrinking in share). The operator's example (the last 14,
  windows 19-32 today, 5-18 at the cut) is shown beside it, read the same way, not as the rule.

## What is measured (fixed before any number is read)
**Proof that each default is today's rule.** v8 and v11 (the latest version) rebuilt by `update.select` with the
options at their defaults: the same books, weights and boxes as stored, the same measures (Sharpe, yearly at a 20 %
fall); the analysis of v8 and v11 rerun into this run's folder with the default: `direction.json`, `periods.csv`,
`supply.csv` identical to the stored ones (file by file; `analysis.md` compared, its differences named if any).
The cards' tests pass.

**Amendment 1.** On v8's candidates (122) and v11's (129):
- (a) The whole period (in sample): who is refused, in which order, their margins; the portfolio's Sharpe, yearly, worst
  fall, yearly at a 20 % fall, weak windows (step 6's window checks, `portfolio_analysis.periods`), against the
  rule-admitted set (v8, v11).
- (b) **Out of sample** (the time split of `BOX_RULES_TIME_TEST_RUN.md`): the condition read on windows 1-18 only (each
  margin's Sharpe and correlation on the days of windows 1-18), the set it keeps; that set and the rule-admitted set
  judged on windows 19-32: each at its own scale read on 19-32 (`update.at_fall`), the yearly at a 20 % fall, Sharpe,
  yearly, worst fall; each window's return at that scale compared; "beats in b of 14 windows", luck = the chance of b
  or more of 14 by a coin toss (binomial, p = 0.5), as `BOX_RULES_TIME_TEST_RUN.md`.
- (c) Beside the admission-gain night's table (v8 and v10/v11, leave-one-out and greedy on 1-18, judged on 19-32).

**Amendment 2.** On v9 (the base of the loop-aim's 114-candidate table, `night_loop_aim/q2c_candidates.csv`: every
candidate of v11 outside v9 added alone to v9, its gain on windows 19-32):
- (a) **At the cut** (window 18): each box's money left on v9 read (today) on windows 1-18, (the rule) on 10-18, (the
  example) on 5-18. Against the gain on 19-32 of the candidates, by box (8 boxes hold candidates: the box's mean gain)
  and by candidate (its main box's score): Spearman, luck by 2000 shuffles; gains read two ways (Sharpe, yearly at a
  20 % fall). Which box each ranks first, and how that box's candidates did on 19-32.
- (b) **Rolling cuts** (more than one cut, so one cut does not decide): at every cut t = 12 to 28, the boxes ranked by
  today's reading (windows 1-t) and the rule's (the last half of 1-t); each box's candidates' mean Sharpe gain on the
  windows after t (each candidate added alone to v9, as the table); Spearman per cut over the boxes holding
  candidates; the mean over cuts and how many cuts are above 0 (cuts overlap: not independent, said so). Also the
  premise: does a box's money left read at t predict its money left on the next 4 windows (12 boxes)?
- (c) **Which box first** on v11 (the latest analysis) under each reading, with the failed tries (`target_box.ranking`).
**Why this cannot leak:** every number is read from finished records after the fact; the out-of-sample choices read
only days of windows up to the cut; nothing written here is read by a step, a rule or a run.

## Expected outcomes
| # | Outcome | Shown by | What it would mean | Recommendation it leads to |
|---|---|---|---|---|
| S1 | The set kept by the condition read on 1-18 beats the rule set on 19-32 in clearly most windows (luck at or under 5 %) and at a 20 % fall, in both versions | 1(b) | the condition carries across time, unlike the gain test | adopt as rule (operator's go), with its proof |
| S2 | About the same on 19-32 (luck above 20 %, headline measures within a few points) | 1(b) | the condition reads the same noise as the gain test: a strategy's Sharpe over 6 years is too uncertain | do not adopt |
| S3 | Worse on 19-32 | 1(b) | it removes strategies that later pay | do not adopt; the record kept |
| R1 | The recent reading predicts which box's candidates help better than today's, out of sample (box-level rho above 0 and above today's at the cut and on most rolling cuts) | 2(a), 2(b) | the days read were the fault | adopt the option as the direction's rule (operator's go) |
| R2 | Neither predicts (rho about 0 or unstable across cuts) | 2(a), 2(b) | the fault is the quantity (money left), not the days | do not adopt; the step back names the next aspect |
| R3 | The recent reading predicts worse | 2(a), 2(b) | the recent money is noisier | do not adopt |
What we expect most: **S2** (the loop-aim's out-of-sample read of the condition was weak: of 47 passing on 1-18, 13
raise the Sharpe on 19-32; of 67 failing, 10), and **R2** (8 boxes, and money left flips sign within halves too).

## During the run
(filled while it runs)

## Reading
(filled after the measure)

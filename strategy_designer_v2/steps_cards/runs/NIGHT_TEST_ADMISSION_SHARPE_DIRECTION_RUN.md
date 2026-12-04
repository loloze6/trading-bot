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
- **The two options, defaults today's rules** (shared code of the cards, not `trading-bot/`): `combine.choose(..., fit=None)`,
  `combine.fit_filter`, `combine.rule5`, `update.select(..., fit=False)`; `analyse_portfolio.analyse(..., recent=False)`,
  `directions(..., recent=False)`, `recent_half`. No CLI flag: nothing can build a version with them by accident.
  Tests added (`test_update.py`: the condition refuses a weaker copy, the same set whatever the order, off by default;
  `test_analyse_portfolio.py`: the recent half, off by default). Writing that test revealed a defect of my first
  `recent_half`: one window gave no window (half of 1 rounded down is 0); fixed to "at least one" before any measure
  used fewer than 12 windows.
- **The proof that the defaults are today's rules** (`proof_default.json`, `proof_base.json`): v8 and v11 rebuilt by
  `update.select` from their stored candidates give **the same books, weights, box counts, left-out list and
  `boxes.csv`** (byte for byte), and the same measures (v8: Sharpe 2.161, +80.07 % at a 20 % fall; v11: 2.154,
  +78.70 %). Their analyses rerun with the default: v11's five files identical to the stored ones; v8's `direction.json`,
  `supply.csv`, `analysis.md` differ from the stored ones **only in the visibility counts** (ideas tried, confirmed,
  paying per box and kind: runs were merged after v8's analysis was written; the money columns are the same); rerun by
  the code before the options (the branch's base, copied for the time of the proof then removed), the five files of
  both versions are identical to the code with the options. The proof's analysis copies (`proof/`) are not committed
  (1.3 MB; the comparison is in the json).
- The cards' tests on the pinned venv: **345 passed** (343 before, plus the two options' tests; 7 min 38 s; `night_test_admission_sharpe_direction/tests.log`).
- Nothing refused by a permission check. No model call. The scripts: `a1_admission.py`, `a2_direction.py`,
  `a2c_first_box.py` (`a1_v8.json`, `a1_v11.json`, `a2_direction.json`, `a2_rolling.csv`, `a2c_first_box.json`, the logs).

## Reading
(2026-12-04, about 02:30 Paris)

**Outcomes: S3 for the admission, R2 for the direction.** Neither amendment carries out of sample.

### 1. Admission by the Sharpe condition
**(a) The whole period (in sample, `a1_v8.json`, `a1_v11.json`)**
| Set | Books | Refused (margin) | Sharpe | Yearly | Worst fall | Yearly at a 20 % fall | Weak windows |
|---|---|---|---|---|---|---|---|
| v8, rules (as built) | 15 | - | 2.161 | +21.6 % | 6.57 % | +80.1 % | 6 (w12, 18, 21, 28, 30, 31) |
| v8 with the condition | 14 | 067-02.b1.b1.d3 (-0.10) | **2.171** | +21.0 % | 6.57 % | **+77.4 %** | 6 (the same) |
| v11, rules (as built) | 16 | - | 2.154 | +21.9 % | 6.71 % | +78.7 % | 7 (also w19) |
| v11 with the condition | 14 | 103-02.g1.d1.b1 (-0.22), then 067-02.b1.b1.d3 (-0.10) | **2.171** | +21.0 % | 6.57 % | **+77.4 %** | 6 |
On both versions the condition keeps the same 14 (v8 less 067-02). It raises the Sharpe (what it is built to do) and
lowers the yearly return at a 20 % fall by 2.7 points against v8 (1.3 against v11): a higher Sharpe is not a better
return at equal risk when the worst fall does not move (6.57 % both). It refuses 103-02, as the loop-aim night said.

**(b) Out of sample: the condition read on windows 1-18, the sets judged on windows 19-32** (14 windows, 1,690 days;
each set at its own scale read on 19-32)
| Candidates | Refused on 1-18 (margin) | Books | At a 20 % fall: rules / condition | Sharpe: rules / condition | Condition beats the rules in | Luck |
|---|---|---|---|---|---|---|
| v8's | 067-02.b1.b1.d3 (-0.23), 031-01.g1 (-0.08) | 13 | +38.3 % / **+35.7 %** | 1.458 / 1.424 | **5 of 14** | 91 % |
| v11's | 103-02.g1.d1.b1 (-0.52), 067-02.b1.b1.d3 (-0.23), 031-01.g1 (-0.08) | 13 | +39.5 % / **+35.7 %** | 1.473 / 1.424 | **3 of 14** | 99 % |
| (not fair: read on the whole period, saw 19-32) v8's / v11's | as (a) | 14 | +38.3 / +38.4; +39.5 / +38.4 | 1.458 / 1.447; 1.473 / 1.447 | 9 / 6 of 14 | 21 % / 79 % |
On 1-18 the chosen set is better (Sharpe 2.62 against 2.60 and 2.58: chosen on it); on 19-32 it is worse on every
headline measure and beaten in most windows. Even the condition that saw 19-32 does not beat the rules there.

**(c) Beside the admission-gain night** (`NIGHT_ADMISSION_GAIN_RUN.md`, same split, same judge)
| Test chosen on 1-18, judged on 19-32 | v8: at a 20 % fall (rules +38.3 %) | v8: windows | v10/v11: at a 20 % fall (rules +39.5 %) | v10/v11: windows |
|---|---|---|---|---|
| Gain, leave-one-out | +31.5 % | 3 of 14 | +35.3 % | 4 of 14 |
| Gain, greedy | +38.7 % | 6 of 14 | +34.6 % | 5 of 14 |
| **Sharpe condition (tonight)** | **+35.7 %** | **5 of 14** | **+35.7 %** | **3 of 14** |
**Not different.** The condition is one formula with no free number, but it reads the same thing the gain test reads:
how a strategy and the portfolio did together on the period chosen on. A strategy's Sharpe over 6 years at 1/10 of
the money is too uncertain (the loop-aim night: about +-0.3) for the sign of a margin of -0.08 to -0.23 to persist.
And it refuses 103-02 again, which on 19-32 helped (v10 against v8 there: +39.5 % against +38.3 %, 9 of 14).

### 2. The direction read on the recent windows
**(a) At the cut (window 18; v9's money left; the 114 candidates' gains on 19-32; `a2_direction.json`)**
| Reading | Windows read | First box | Box level (8 boxes): rho with the mean Sharpe gain / with the gain at a 20 % fall | Candidate level (114): Sharpe / at a 20 % fall |
|---|---|---|---|---|
| Today (every window) | w1-w18 | rising agitated long | -0.10 (luck 60 %) / +0.12 (40 %) | +0.35 / +0.37 |
| **The rule (recent half)** | w10-w18 | rising agitated long | **-0.21 (71 %) / -0.21 (72 %)** | +0.20 / +0.26 |
| The example (last 14) | w5-w18 | rising agitated long | -0.10 (61 %) / +0.07 (43 %) | +0.33 / +0.38 |
All three send the loop to rising agitated long, whose 42 candidates lowered v9's Sharpe on 19-32 on average
(-0.025; 11 of 42 raised it). The candidate-level figures are the contrast of the two big boxes (42 and 39
candidates; one score per box), the same for every reading; by box, none predicts.

**(b) Rolling cuts t = 12 to 28 (17 cuts, overlapping; `a2_rolling.csv`)**
| Reading | Mean rho, box level (8 boxes) | Cuts with rho above 0 | Its first box was the best box after | Mean Sharpe gain of the first box's candidates after | Premise: money left at t against money left on the next 4 windows (12 boxes), mean rho; cuts above 0 |
|---|---|---|---|---|---|
| Today | +0.12 | 12 of 17 | 3 of 17 | -0.010 | +0.01; 6 of 17 |
| **The rule (recent half)** | +0.16 | 13 of 17 | 3 of 17 | -0.008 | **-0.09; 6 of 17** |
| The example (last 14) | +0.09 | 10 of 17 | 2 of 17 | -0.021 | +0.10; 8 of 17 |
A box-level rho of +0.16 over 8 boxes is far from luck (one cut's luck at +0.2 is about 30 %); the three readings
choose the same first box (rising agitated long) at 13 of 17 cuts for the rule; and none of them forecasts even a
box's own money left a year later (the premise: rho about 0). The money left does not persist, whichever days it is
read on.

**(c) Which box first on v11** (`a2c_first_box.json`; with the failed tries, as the loop ranks)
| Reading | Windows | Box by money | First in the loop's ranking (divided by 1 + failed tries) |
|---|---|---|---|
| Today | w1-w32 | rising agitated long (+166.6) | **choppy agitated long** (+57.1, no failed try) |
| The rule (recent half) | w17-w32 | **rising agitated short** (+41.9) | **falling agitated long** (+34.1 / 3 = 11.4) |
| The example (last 14) | w19-w32 | falling agitated long (+21.8) | falling agitated long (7.3) |
The recent reading would move the loop from long boxes in the bull drift to falling agitated long (and by money alone
to a short box, rising agitated short, where 26 ideas tried have not become candidates). It changes the box; nothing above says the
new box is better.

### Step back: what do they show?
1. **The admission:** two forms of "does it help the portfolio?" (a gain test, the textbook Sharpe condition) chosen on
   2016-2021 both do worse on 2022-2026 than the rules. The help of one strategy at 1/10 of the money is noise at this
   sample length, whatever formula reads it. Rules 1 to 4 (real, earns in its boxes, not a duplicate) are what carries.
2. **The direction:** the fault is not the days read. Money left, on any span, does not predict where candidates will
   help, nor even itself a year later. The loop-aim night's finding stands: what predicts a candidate's help is its own
   correlation with the portfolio, a property of the strategy, and tonight shows that even that, turned into an
   admission bar, does not carry out of sample.
3. **Aspects not measured** (the operator's rule: a dead end means step back): (i) the direction without a box (runs
   by kind of idea only, or "low correlation with the portfolio" as the brief's theme rather than a box); (ii) a test
   on more candidates than v9's 114 (r01, r04 not merged); (iii) the condition on the unseen or final coins (never read
   by rule); (iv) the judge: every comparison here rests on a 14-window half, whose luck figure cannot separate a few
   points a year.

## Recommendations
| Amendment | Recommendation | Why |
|---|---|---|
| 1. Admission by the Sharpe condition | **Do not adopt.** Remove the option and its test on the operator's go (obsolete; this run is the record) | out of sample it is worse than the rules in both versions (5 and 3 of 14 windows, -2.6 and -3.8 points a year at a 20 % fall), as the gain test was; in sample it trades return at equal risk for Sharpe; it would have refused 103-02, which helped on 2022-2026 |
| 2. The direction on the recent half | **Do not adopt.** Same: remove the option on the operator's go | by box it predicts no better than today's (at the cut worse: -0.21 against -0.10; rolling +0.16 against +0.12, both noise); the money left does not persist on any span; it would move the loop to other boxes with no evidence they help |
| Next (proposal, not built) | a topic card: a run's direction by **the candidate's fit, not the box**: the brief asks for ideas whose returns are unlike the portfolio's (low correlation), judged as tonight before any adoption | the only measured predictor of help (correlation with the portfolio, loop-aim night) is a property of the strategy; the direction is where it can steer the search without becoming an admission bar fitted on the past |

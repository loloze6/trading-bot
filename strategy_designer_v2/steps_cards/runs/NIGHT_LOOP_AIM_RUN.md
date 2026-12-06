# The loop's aim (night of 2026-12-03): why did 103-02 make v10 no better, and does a box's money left predict a strategy that helps? (written before the measure)

**The operator (2026-12-03):** "the strategy that made no better portfolio: any analysis to know why? and possibly
improve the workflow?" Asked of a night session by the designer's session. No model call. READ AND MEASURE ONLY:
finished records (the common records on the 25 portfolio coins, the versions, the analyses, the register); no rule
changed, nothing in `trading-bot/`, no new version in `combine/portfolios/`, the final coins never read, the sealed
holdout never opened. Scripts and outputs: `night_loop_aim/`, pinned venv `/home/user/venv`, branch
`night-reading-loop-aim`. The leave-one-out of the portfolio's strategies (a gain test at admission) is measured by
another night session (`NIGHT_ADMISSION_GAIN_RUN.md`, branch `night-measure-admission-gain`): not repeated here; its
reading is cited when pushed.

## Purpose
Three questions:
1. **Why** did v10, which added `loop20261203b_r02_run__103-02.g1.d1.b1_wide-day-lift-more-coins_1d` (choppy calm
   long, a box of 9 others, weight 0.1) to v9's 15, end slightly worse at equal risk (+78.7 % a year at a 20 % worst
   fall against +80.1 %; Sharpe 2.154 against 2.161)?
2. **Is the loop aiming right?** The direction sent r02 to choppy calm long because the box had money left (need minus
   supply: +28.85 points on v8). Does a box's money left predict that a strategy found there improves the portfolio?
3. **The workflow:** the one change a practitioner would make (the direction, the target choice, the admission, or
   none), as a proposal with its gain, effort and risk; not built.

## Method (every choice fixed before any number is read)
**The words.** *The gain at equal risk* of a change: the yearly return at a 20 % worst fall (`update.at_fall`) of the
portfolio after it, minus before it, each at its own scale, each on its own days (`update.measure`'s days). Portfolios
are rebuilt from the stored books and weights (`portfolio.json`) by rule 6 (`combine.portfolio`) on the common records;
the rebuild must give the stored measures (checked first).

**Q1, 103-02 (v9 → v10).**
- (a) Its own return: in its box (`boxes.csv` of v10: presence, mean daily return, days) and on every window (its
  common record alone, weight 1; then its weighted contribution to v10, from `portfolio_analysis/v10/contributions.csv.gz`).
- (b) Rule 4: its correlation in size with each of the 9 other strategies placed in choppy calm long, on the days of
  the boxes they share (`combine.shared_days_correlation`, the rule's own measure), with the days; how far from 0.6.
- (c) Rule 5: every weight that changed between v9 and v10 (`portfolio.json`).
- (d) Exposure: the coin-days it holds a position; how many of them no other strategy of v9 held; their share in the
  weak windows (v10's: w12, w18, w19, w21, w28, w30, w31).
- (e) Which windows it costs: per window, v10's return minus v9's, each at its own scale (k_v10, k_v9) and unscaled;
  the sum of the differences; the windows where v10 loses most, and whether 103-02's own contribution or the scale
  explains them; the worst fall of each and when.
- (f) The similarity register (`ideas_similarities_check/register/`): its nearest relative, how much that book
  explains, who acts first.

**Q2, money left against gain.**
- (a) The real changes: each version step whose strategies changed (v3 to v11), each strategy added, its boxes, the
  money left of those boxes in the direction of the version before (when that version has one; the rule of that day
  named), and the step's gain at equal risk (INDEX). Expected: too few to judge alone (two or three steps).
- (b) **Leave-one-in on v9** (the version before v10): every candidate of v11 not in
  v9's portfolio, added alone to v9's books, the weights recomputed by rule 5 (1 / the count of its most crowded box,
  the new one counted), rules 2 and 4 **not** applied (the question is the direction's: "a strategy found in this box",
  not the admission). Its gain at equal risk against v9. Its box's money left: the score in v9's direction of the box
  where it holds most of its days (its main box; also the presence-weighted mean over its boxes). Read: Spearman rank
  correlation between money left and gain over all candidates, its sign and its luck (a permutation test, 2000
  shuffles); the mean gain by main box; the share of candidates with a gain above 0 by box. Also on each half of the
  windows (1-18 and 19-32), the gain read on that half, so that one period does not carry it.
- (c) **The box's own benchmark**: for each of the 12 boxes, the book the need is defined by (a full position on the
  box's side on every portfolio coin-day in the box, the coin's regime at the previous close; its daily return the
  coin's close-to-close return signed, averaged over the day's coins as rule 6 does), added to v9 at the weight
  103-02 got (0.1). Its gain at equal risk against the box's money left. This asks the direction's premise directly:
  is the money a full position takes in a box money the portfolio wants?
- (d) The "regime or strategy" diagnostic (`orchestration/regime_or_strategy/`) read by hand on v9, v10, v11, every
  window and the weak windows (E24: "read it on each new version, 3 or more"); and on 103-02's common record.

**Why this cannot leak:** every number is read from finished records after the fact; the benchmark book of (c) reads
the coin's regime at the previous close (closes up to that day) and the next close-to-close return, as the direction's
need does; nothing it gives is read by a step, a rule or a run.

## Expected outcomes
| # | Outcome | Shown by | What it would mean |
|---|---|---|---|
| W1 | 103-02 repeats what its box already holds: a correlation with one box mate close under 0.6 (0.4 to 0.6), most of its coin-days already held by others | (b), (d), (f) | rule 4's bar lets in near duplicates; the loss is dilution |
| W2 | 103-02 earns little at its weight and its cost sits in a few windows (weak ones), within the noise of one strategy at 0.1 | (a), (e) | no defect: a small, noisy addition; the other session's leave-one-out says whether a gain test would help |
| W3 | 103-02's loss comes from the weights: it took weight from 067-02 (0.1111 → 0.1), which paid more | (c), (e) | rule 5's 1/n dilutes the better strategy; a weights question, not the direction's |
| D1 | Money left does **not** predict the gain (Spearman near 0 or negative; luck above 10 %), and the box benchmarks' gain does not follow money left | (b), (c) | the direction aims at the wrong quantity: money (return), not what the portfolio lacks at equal risk |
| D2 | Money left predicts the gain (Spearman clearly above 0, luck at or under 5 %, on both halves) | (b), (c) | the aim is right; 103-02 is noise (W2) |
| D3 | The real changes (a) are too few to judge alone | (a) | expected: (b) and (c) carry the reading |
What we expect most: **W1 or W2 with D1**: the need is a full long position in an up-drifting market, so the boxes with
most money left are those where holding earns most; a strategy there adds return and the same risk the portfolio
already carries (the coins' drift), which at equal risk need not help.

## During the run
- The rebuild from the stored books and weights gives every version's stored measures exactly (v7 to v11: Sharpe,
  yearly at a 20 % fall, 3864 days; `night_loop_aim/check_rebuild.json`; v7's scale 2.934 against 2.933 stored).
- **Added after the first numbers, not fixed before** (said so they are read as such): `q1_fall.py` (which days made
  each version's worst fall, once (e) showed the loss sits in 2016-2017 windows where 103-02 hardly trades);
  `q2b_out_of_sample.py` (the box scores read on windows 1-18, judged on 19-32; and the same test at the level of the
  8 boxes, once the candidate-level test looked strong); `q2c_marginal_sharpe.py` (the textbook condition, once the
  candidate's correlation with v9 came out as the best predictor).
- The diagnostic's first call on 103-02's record named a wrong folder and failed; rerun with the right one.
- The cards' tests on the pinned venv: 343 passed (6 min).
- Nothing refused by a permission check. The other night session (admission gain) had pushed its v8 measure, no
  reading yet, when this file was written: not cited.

## Reading
(2026-12-04, about 01:00 Paris; files under `night_loop_aim/`)

**Outcomes: W1 and W2 (with a measure artefact), D1 at the level of boxes, D3.** 103-02's "worse at equal risk" is
one week of January 2017 on three coins; from 2018 on, v9 and v10 are equal. It repeats what the portfolio already
holds (its coin-days are 2261 of 2262 already held; its money is the box's money at the turns, like the portfolio's).
A box's money left does not predict that a strategy found there helps: 12 of 114 candidates added to v9 raise the
equal-risk return, and the boxes' order by money left has no link with their candidates' gains (8 boxes, rho +0.14).
What predicts a candidate's help is its own correlation with the portfolio.

### 1. Why v10 is no better (103-02)
| What | Number | File |
|---|---|---|
| Its box | choppy calm long, 98.8 % of its 2250 held coin-days; mean +0.38 % a day there | `q1_103_02.json` |
| Alone (weight 1, its 12 coins) | +48.0 points over 3622 days; Sharpe 0.63, yearly +4.7 %, worst fall 16.9 % | idem |
| In v10 (weight 0.1) | +3.70 points (choppy calm long +4.01); in the 7 weak windows -0.61 | idem |
| Weights changed (rule 5) | only 067-02 (choppy calm long): 0.1111 to 0.1; the box went from 9 to 10 | idem |
| Rule 4, its 9 box mates (bar 0.6) | highest 0.51 with 018-05 (1326 days), then 0.47 (001-01), 0.40 (030-03), 0.34 (067-02), the rest 0.15 to 0.28 | idem |
| Exposure added | 2262 coin-days in a position: **2261 already held by a v9 strategy**; 28 % of them in the weak windows | idem |
| The register | nearest relative: its own sibling 103-02.g1.d1.b1.g2 (69 % explained, not in the portfolio); in v9 at most 13 % (018-05), 12.5 % (067-02); same period, no one leads | idem |
| Unscaled | v10 +214.8 points against v9 +211.6 (**+3.1**); yearly +21.9 % against +21.6 %; Sharpe 2.154 against 2.161 | idem |
| At equal risk | the scale for a 20 % fall drops 3.154 to 3.067 (-2.8 %): every window loses at the new scale, even w1-w6 where 103-02 holds nothing; sum -8.9 scaled points; v10 better in 11 of 32 windows | `q1_windows.csv` |
| **Why the scale dropped** | v10's worst fall (unscaled) 6.71 % against 6.57 %: **4 to 11 January 2017**, when the portfolio holds **3 coins**; 103-02 held LTC there and lost 0.25 points; 067-02's smaller weight gave back 0.04. v9's own worst fall was March 2017 (6.57 %), its second January 2017 (6.51 %): five falls of v9 lie between 6.35 % and 6.57 % | `q1_fall.json` |
| From 2018 on (no 3-coin years) | yearly at a 20 % fall: v9 +65.93 %, v10 +65.92 % | idem |
| Parts | 103-02 added with v9's weights untouched: 78.3 %; the reweighting alone (067-02 at 0.1, no 103-02): 79.8 % | idem |
| Regime or strategy, its record alone | +52.1 points: label late (the turns) **+40.9 ± 19.1**, label held +7.8 ± 10.0 | `ros_103-02.txt` |
Reading: the drop of 1.4 points a year at equal risk is one week in the thinnest years, read through a measure that
rests on the single worst fall (its five worst falls lie within 0.2 point of each other: any book touching one of
them moves the scale). Under it, 103-02 adds +3.1 points of return and almost no risk; but it adds nothing **new**:
it trades on coin-days the portfolio already holds, with the portfolio's drift (correlation 0.40 with v9), and its
money, like the portfolio's in that box, is made at the turns, not while choppy calm holds. The textbook condition for
an addition to raise the Sharpe (its Sharpe above its correlation times the portfolio's: 0.63 against 0.40 × 2.16 =
0.86) fails by 0.23: it could not raise the Sharpe, and it did not (-0.007).

### 2. Is the loop aiming right?
**(a) The real changes (v3 to v11).** Three steps changed the strategies: too few, and none but one came from a run
aimed by the direction (D3).
| Step | Added (box) | Cause | Money left of its box in the direction before | Gain at equal risk |
|---|---|---|---|---|
| v6 to v7 | 8 strategies, 3 removed | one generation (register rebuilt), not a run | v6's direction was the older rule (shares of days), not money | +12.9 points (47.9 to 60.8 %) |
| v7 to v8 | 077-01.b1 (choppy agitated long) for 077-01; 4 removed | rule 2 per box (2026-12-02), not a run | +61.64 (4th of 12) | +19.3 (60.8 to 80.1 %) |
| v9 to v10 | 103-02 (choppy calm long) | run r02, aimed there by the loop | +28.85 (5th of 12; 5th of the 5 above 0) | **-1.4** (80.1 to 78.7 %) |
The campaign's 3 merged runs (r03 rising agitated long, r02 choppy calm long, r05 rising calm long; 78 ideas tested,
7 confirmed and profitable) gave 7 new candidates; 1 admitted; added alone to v9, **none raises the equal-risk return**
(-0.2 to -25.3 points), one raises the Sharpe by 0.002 (`q2c_candidates.csv`). Their correlation with v9: 0.36 to 0.45
for the six long ones.

**(b) Leave-one-in on v9: 114 candidates** (every candidate of v11 outside v9, added alone, rule-5 weights).
| | Count |
|---|---|
| Raise the yearly return at a 20 % fall | 12 of 114 |
| Raise the Sharpe | 28 of 114 |
| Raise the yearly at a 20 % fall from 2018 on | 18 of 114 |
| By main box (money left on v9): rising agitated long (+166.6) | 3 of 42 raise it; mean -8.6 points |
| falling agitated long (+66.7) / rising calm long (+65.6) / choppy agitated long (+57.1) | 1 of 2 / 0 of 8 (mean -22.0) / 1 of 2 |
| choppy calm long (+28.9) | 1 of 7; mean -4.1 |
| falling calm short (-9.9) / falling calm long (-22.7) / rising agitated short (-199.4) | 2 of 13 / 4 of 39 / 0 of 1 |
Rank correlation (Spearman) of the main box's money left with the gain, over the 114 candidates (luck: 2000 shuffles):
| Gain read on | Money left | The candidate's correlation with v9 (lower is better) |
|---|---|---|
| Yearly at a 20 % fall, all windows | -0.03 (luck 78 %) | -0.14 (15 %) |
| Sharpe, all windows | +0.26 (0.8 %) | **-0.38 (0 %)** |
| Yearly at a 20 % fall, windows 1-18 / 19-32 | -0.10 / +0.38 | -0.10 / -0.12 |
| Sharpe, windows 1-18 / 19-32 | +0.09 / +0.33 | **-0.45 / -0.22** |
| Out of sample: score read on 1-18, gain on 19-32 (yearly / Sharpe) | +0.37 / +0.35 | +0.13 / +0.23 (minus the correlation) |
**But the money left is one number per box, and the 114 candidates sit in 8 boxes** (42 in rising agitated long, 39
in falling calm long): counted by box, the link vanishes. Box by box (8 points): money left against the mean gain,
rho +0.14 (all windows), 0.00 (Sharpe), +0.12 out of sample (yearly), -0.10 (Sharpe); no luck under 70 %. The
candidate-level figures above come from the contrast of the two big boxes, not from the order of the boxes.
**And the money left of a box changes sign between halves** (`q2b_out_of_sample.json`): rising agitated long +191.3
points on windows 1-18, **-24.7 on 19-32**; choppy agitated long +63.3 / -6.3; falling calm long +5.7 / -28.4. The
order of the 12 boxes on one half against the other: rho -0.20. The direction's first box is the 2016-2021 bull
market's drift.

**(c) The boxes' own benchmarks** (the need's full position, added to v9 at 0.1; `q2_box_benchmarks.csv`):
| Box | Money left | Gain, yearly at a 20 % fall (points) | Gain, Sharpe | Correlation with v9 | Residual against v9 (information ratio) |
|---|---|---|---|---|---|
| rising agitated long | +166.6 | -0.1 | -0.029 | 0.32 | +0.12 |
| falling agitated long | +66.7 | **+3.6** | **+0.021** | 0.10 | +0.30 |
| rising calm long | +65.6 | -13.5 | -0.057 | 0.43 | -0.29 |
| choppy agitated long | +57.1 | -1.5 | -0.018 | 0.25 | +0.01 |
| choppy calm long | +28.9 | -9.9 | -0.073 | 0.37 | -0.47 |
| falling calm long | -22.7 | -21.6 | -0.134 | 0.13 | -0.28 |
| choppy calm short | -51.6 | -2.0 | **+0.043** | -0.37 | +0.47 |
The full position in the box with most money left adds nothing at equal risk; in choppy calm long it costs 9.9 points.
Money left against the benchmark's gain, 12 boxes: rho +0.46 (luck 13 %), +0.64 on windows 1-18, -0.32 on 19-32.
The residual (a standard "what the portfolio lacks at equal risk") is no steadier: its order on one half against the
other, rho -0.01.

**(d) "Regime or strategy" on v9, v10, v11** (E24; `ros_*.txt`, `ros_by_box.csv`). Whole: none beyond noise on any
version (v9 every window, the regime label: late +86.4 ± 14.5, held +63.7 ± 13.3; weak windows: late +6.0 ± 4.1,
held -5.2 ± 4.0). v11 equals v10 (same 16 strategies). By box, the portfolio's long money sits in two kinds of box:
| Box (v9, every window) | Label held | Label late (the turns) |
|---|---|---|
| rising agitated long | +36.5 ± 7.3 | -2.6 ± 2.3 |
| rising calm long | +33.7 ± 6.9 | +5.5 ± 6.3 |
| choppy calm long | **-7.5 ± 3.1** | **+28.7 ± 7.3** (v10: -6.9 / +31.2) |
| falling calm long | -7.9 ± 4.2 | +28.4 ± 4.9 |
| choppy agitated long | +4.7 ± 3.4 | +14.8 ± 6.9 |
| falling agitated long | +0.5 ± 1.7 | +5.5 ± 1.7 |
In choppy calm long, a long position **loses while the label holds** and earns when it was late (the coin was already
leaving chop). r02 was sent to find a specialist of choppy calm; it found 103-02, which earns at the turns (+40.9 late,
+7.8 held), the money the portfolio already takes there. E24's reopening condition ("runs aimed at boxes whose money
is at the turns keep finding nothing") is met once (r02), not "keep": r01 (choppy agitated long, also turn money)
and r04 (falling agitated long) are not merged yet.

### Step back: what does it show?
1. **The equal-risk number misled the reading of v10.** "Yearly at a 20 % worst fall" rests on the single worst fall,
   and v9's five worst falls lie within 0.22 point of each other, the two worst in 2017 with 3 coins. Any strategy
   that trades one of those weeks moves every window's scaled return. Read from 2018 on, or by Sharpe, v10 equals v9.
   It is in no rule (informative); the operator read it as the verdict.
2. **The direction aims at return the portfolio already has.** Its need is a full long position: in a market that
   drifts up, the boxes with most money left are where holding earned most, mostly in 2016-2021. Strategies found
   there carry the same drift (correlation 0.36 to 0.45 with the portfolio, Sharpe 0.5 to 0.9) and cannot clear the
   bar to raise a portfolio at Sharpe 2.16 (their Sharpe must exceed about 0.8 to 1.0). The order of the boxes by money
   left does not predict which box's candidates help (8 boxes, rho about 0), and it flips between halves.
3. **What does predict a candidate's help is a property of the candidate, not of its box:** its correlation with the
   portfolio (Sharpe gain: rho -0.38 over all windows, -0.45 and -0.22 on each half; out of sample +0.23 for minus the
   correlation). The textbook condition (own Sharpe above correlation × the portfolio's Sharpe) sorts the 114 exactly
   in sample (all 28 that raise the Sharpe pass it; 0 of the 70 that fail it raise the Sharpe; all 12 that raise the
   equal-risk return pass it), and weakly out of sample (read on 1-18: of 47 that pass, 13 raise the Sharpe on 19-32;
   of 67 that fail, 10; rank correlation +0.29).
4. Unmeasured aspects (the operator's rule: a dead end means step back): the direction's need read on the second half
   only (the recent market) was not tested as a rule; the kinds of idea inside a box were not read; r01 and r04 are not
   merged; the admission gain test is the other night's.

## Proposal for the operator (not built)
**Recommended: one portfolio-fit bar, the standard marginal condition, recorded for every candidate and used by
combine's admission: a candidate is admitted only when its Sharpe on its common record exceeds its correlation with the
portfolio of the other admitted strategies times that portfolio's Sharpe.** It replaces nothing in the direction.
| | |
|---|---|
| Why here and not in the direction | the help is a property of the strategy (its correlation with what is held), measured where the strategy and the portfolio both exist; no box score tested tonight predicts it (money left, the box benchmark's residual: both flip between halves) |
| Why this rule | the standard, exact condition for an addition to raise a portfolio's Sharpe at a small weight; one formula, no free number; it sorted the 114 candidates exactly in sample; it would have refused 103-02 (0.63 < 0.86) and 5 of the campaign's 7 candidates, all of which lower the equal-risk return |
| Expected gain | small and mostly negative risk avoided: on today's records it keeps v9 instead of v10 (+1.4 points a year at a 20 % fall, +0.007 Sharpe); its real use is to stop admitting the drift again and again as the loop adds long strategies, and to tell the loop's stop rule a true "no change" |
| Effort | small: a function in `combine/helper/` (the correlation and Sharpe of each candidate against the portfolio of the others, iterated in brief order like rule 4), its tests, and the proof (v8 to v11 rebuilt, files compared, the differences named); shared code: the operator's go |
| Risk | the Sharpe of a strategy over ten years is uncertain (about ± 0.3), so the bar is noisy; out of sample it was weak (13 of 47 against 10 of 67); order effects (the portfolio "of the others" depends on who is admitted). Before adopting: the time-split test (`BOX_RULES_TIME_TEST_RUN.md`'s halves), and read beside the admission-gain night's result, which tests the same question by rebuilding |
| Also (no rule; reading) | read a version's change by Sharpe and by the yearly at a 20 % fall **from 2018 on** beside the headline, so one 2017 week with three coins does not decide the reading |
Not recommended now: changing the direction's score (no box score tested predicts; a change would be blind) and E24
(one round only; reopen with r01 and r04 merged).

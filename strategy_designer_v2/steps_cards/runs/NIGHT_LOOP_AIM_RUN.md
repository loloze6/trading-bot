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

## Reading
(to be written after the measure)

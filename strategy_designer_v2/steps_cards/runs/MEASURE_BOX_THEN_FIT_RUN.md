# Test: "box then fit", across time (2026-12-04; written before the measure)

Asked by the designer's session (operator's go, 2026-12-04: measure only), carrying out the recommendation of
`MEASURE_HELP_BOX_KIND_FIT_RUN.md` (its option (c)). Finished records only: the 114 candidates outside v9
(`night_loop_aim/q2c_candidates.csv`), each added alone to v9 at its rule-5 weight, as in
`TEST_DIRECTION_BAR_PICKING_RUN.md`. No backtest, no model call, nothing in `trading-bot/`, no portfolio version, the
final coins never read, the sealed holdout never opened. Script and outputs: `measure_box_then_fit/`, pinned venv
`/home/user/venv`, branch `measure-box-then-fit`.

## Purpose
On one split (windows 1-18 read, 19-32 judged), the box and the fit together explained 28 % of a candidate's help to
v9, against 16 % and 7 % alone. Does a ranking built on the two, read only on the windows before a cut, pick candidates
that help v9 more after the cut, at every rolling cut 12-28? And better than today's ranking, than each half alone, and
than chance?

## Business definitions (plain words; one rule for every cut)
- **A candidate's help over some windows**: v9's Sharpe with the candidate added, minus v9's Sharpe, on those windows
  (the bar-picking test's rolling gain, same portfolios, same weights).
- **Step 1, the box step (avoid harmful boxes):** at cut t, a box's **help so far** is the mean help, on windows 1..t,
  of the candidates whose main box it is. **A box is allowed when its help so far is at least the mean help so far of
  all 114 candidates** (it hurts no more than the average candidate). Why this rule: it is the simplest one already
  defined by the last run (a box's mean help), it needs no date for when an idea was tried (the failed tries,
  `common/direction.md`, count against the last version and cannot be placed at a past cut), and it always leaves
  boxes allowed (a fixed "help so far at least 0" can forbid every box, since most candidates lower v9's Sharpe; it is
  shown beside, not used for the verdict).
- **Step 2, the fit step (rank by margin):** within the allowed boxes, candidates ranked by their **margin** read on
  windows 1..t: own Sharpe - (correlation of its daily return with v9's) x v9's Sharpe (the textbook rule: a strategy
  helps when its Sharpe exceeds its correlation times the portfolio's).
- **The top of a ranking:** its first 10 candidates (about a tenth of 114); the first 20 shown beside.
- **Judged after the cut:** each candidate's help on windows t+1..32.
- **Why this cannot leak:** every score at cut t reads only windows 1..t (the candidates' and v9's daily returns up to
  the last day of window t); the help it is judged on reads only windows after t; finished records read after the fact;
  nothing written here is read by a step, a rule or a run.

## Rankings compared (same cuts, same candidates)
| | Ranking | Its top |
|---|---|---|
| **B+F** | box step, then margin | first 10 of the allowed boxes by margin |
| (a) today | the direction's box (first by today's money left at the cut, as the bar-picking test), any candidate | all candidates of that box (their mean: what "any candidate" gives on average) |
| (b) margin alone | margin, no box step | first 10 by margin |
| (c) box alone | box step, any candidate of the allowed boxes | all candidates of the allowed boxes |
| (d) random | any candidate | all 114 (their mean) |
Reported per ranking, over the 17 cuts: **mean help after the cut** of its top, **share helping** (help above 0), cuts
where it beats random, and the **luck figure**: the share of 2,000 random draws of the same number of candidates at
every cut whose mean help over the cuts is at least the ranking's.

## Expected outcomes
| # | Outcome | Meaning | Recommendation |
|---|---|---|---|
| F1 | B+F's top helps more than (a), (b), (c) and (d), on most cuts, luck under 5 % | box and fit add up across time | propose where the ranking sits in the loop (gain, effort, risk) |
| F2 | Margin alone does as well as B+F (box step adds nothing across time) | the box's share on one split was not persistent | propose margin alone; the box step dropped |
| F3 | Box alone does as well (fit adds nothing) | fit's share was one split's | keep the box as unit; reject fit |
| F4 | No ranking beats random beyond luck | neither persists across cuts | step back to the next aspect (the judge) |
Expectation: between F1 and F2 (fit's rank correlation held out of sample once, +0.29; the box's harm on one split is
the untested part). With 114 candidates of which about 1 in 5 help, a top of 10 is noisy at a single cut: only what
holds over most cuts counts.

## Results
(Filled after the measure.)

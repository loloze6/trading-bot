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

## Results (read after the measure; `measure_box_then_fit/`: `measure.py`, `per_cut.csv`, `results.json`, `log.txt`)
**Check first:** at cut 18 the margin computed here equals the night loop aim's `margin_h1` for all 114 (largest
difference 0.0); the help per cut uses the bar-picking test's portfolios unchanged.

**The box step at work:** 5 boxes allowed at 13 of 17 cuts (choppy agitated long, choppy calm long, falling agitated
long, rising agitated long, rising agitated short); 4 at 2 cuts, 6 at 2 cuts. Always out: falling calm long and
falling calm short (52 candidates), rising calm long at 15 cuts. About 54 of 114 candidates are allowed.

### Over the 17 cuts (help = change in v9's Sharpe after the cut; luck = random draws of the same size doing as well, of 2,000)
| Ranking | Candidates in its top | Mean help after | Share helping | Cuts above random | Luck |
|---|---|---|---|---|---|
| **B+F (box step, then top 10 by margin)** | 10 | **-0.012** | 23 % | 17 of 17 | 0 % |
| B+F, top 20 | 20 | -0.004 | 39 % | 17 of 17 | 0 % |
| (a) today: the direction's box (rising agitated long at all 17 cuts), any candidate | 42 | -0.010 | 44 % | 17 of 17 | 0 % |
| (b) margin alone, top 10 | 10 | **-0.006** | 37 % | 16 of 17 | 0 % |
| (b) margin alone, top 20 | 20 | -0.017 | 32 % | 15 of 17 | 0 % |
| (c) box step alone, any candidate | 54 | -0.011 | 41 % | 17 of 17 | 0 % |
| beside: box step "help so far at least 0", then margin | 5.6 (fewer than 10 left) | -0.016 | 12 % | 15 of 17 | 0.05 % |
| (d) random: any candidate | 114 | -0.044 | 30 % | | |

**B+F top 10 against each other, cut by cut (it does better at):** (a) today 9 of 17, (b) margin alone 6 of 17, (c) box
alone 8 of 17, (d) random 17 of 17.

**What it shows:**
- **Every ranking beats random, beyond luck, at nearly every cut**: all of them leave out the falling calm candidates
  (long and short), where the harm is. The gain over random (about +0.03 Sharpe) is the gain of **avoiding harm**.
- **Combining the two steps adds nothing:** B+F (-0.012) is level with today's box (-0.010) and with the box step alone
  (-0.011), and below margin alone (-0.006); it beats each on about half the cuts (6 to 9 of 17): a coin toss.
- **No top helps on average:** every ranking's mean help after the cut is below 0; the best share helping is 44 %
  (today's box, any candidate). The ranking picks the least harmful candidates, not helpful ones.
- Read beside: the margin's top 10 does better than its top 20 (the order holds within the first 10), while for B+F
  the reverse; the stricter box rule (help so far at least 0) leaves too few candidates and does worse.

## Reading: which expected outcome
**None cleanly; closest to F2 and F3 together: each step alone does as well as both.** Box step, margin and today's
direction box all avoid the same harm (the falling calm boxes; today's direction box, rising agitated long, is one of
the allowed boxes at every cut), and none of them, alone or combined, finds candidates that help v9 on average. The
28 % of one split (box and fit together) does not turn into a better pick across time.

## Where the ranking would sit in the loop (a proposal only)
| Place | What it changes | Gain (this measure) | Effort | Risk |
|---|---|---|---|---|
| The target box (step 1's direction) | the direction avoids boxes whose candidates hurt so far | none over today: today's box is already an allowed box, and level with B+F (-0.010 against -0.012) | small | a second rule beside the money left and the failed tries, for no measured gain |
| `select_next`'s one score | the margin orders which tested idea to refine next | small and uncertain: margin's top 10 -0.006 against today -0.010, better at 10 of 17 cuts: a coin toss | medium (one term; the margin is computed by `q2c_marginal_sharpe.py`) | orders the search toward the least harmful, not toward ideas that help |
| The brief | step 1 names v9's boxes and asks for less correlated ideas | not measurable here (no candidates of other kinds) | small | prompt change hard to prove |

## Recommendation
**Do not build "box then fit".** Across time it does no better than today's direction box or than either step alone;
its only gain over random is avoiding the falling calm boxes, which today's direction already does. **Step back to
the next aspect:** every ranking's top still lowers v9's Sharpe on average, so the fault is not in ordering the 114
candidates but in what they are: **the idea generation** (77 of 114 are price-trend ideas, 104 use price alone; the
search has not produced candidates that help v9). Next measure proposed: on the same table, the help of the few
candidates that are not price-only or not trend (10 + 37), against the rest, at the same cuts; if they help more, a
brief by kind is the change to test. Untested here: other portfolios than v9, the yearly measure at a 20 % fall,
top sizes other than 10 and 20.

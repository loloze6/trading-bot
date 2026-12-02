# COMBINE_RULES_ADMISSION_WEIGHTS (2026-12-02): admission on the common record, the return check per box, weights by risk read on the past

Asked by the designer for the operator's decisions of 2026-12-02 (next steps A20; evidence: the three pictures of
2026-12-02, `COMBINATION_PICTURE_VARIANTS_RUN.md`, `..._LEAVE_ONE_OUT_RUN.md`, `..._CROWDING_RUN.md`, on their
branches). Branch `combine-rules-admission-weights`. Written before the proofs. No backtest, no model call, no
portfolio version published (nothing in `orchestration/combine/portfolios/` or `orchestration/portfolio_analysis/`),
the final coins never read, no holdout date.

## Purpose
Change the portfolio function `orchestration/combine/` (card, `helper/combine.py`, `helper/update.py`, tests):
1. **Admission (rule 2):** a candidate must also be step 5 confirmed on its common record (step 6's answer there is
   not required: the portfolio judges whether it pays, the operator's ruling of 2026-11-26).
2. **Rule 2's return check, per box:** it must earn (mean return of its positions above 0) in every box rule 1
   places it in, not only on the pool of its boxes.
3. **Weights (rule 5):** rule 5's weight times a risk factor read only on the days before each day, so that the
   strategies contribute about the same risk; the sum of the weights stays rule 5's on every day.
Rules 1, 3 (dropped), 4 (0.6 on the shared boxes' days), 6 and step 10 unchanged.

## The risk factor, fixed before any number (the card, rule 5)
- **A strategy's daily return:** rule 6 applied to it alone (its return on each of its coin-days, the mean over its
  coins that day), on the record judged (the common record).
- **Its volatility on a day:** the standard deviation of its daily returns on the **365 calendar days before that day**
  (the day itself excluded), when at least **90** daily returns fall in them; else unknown.
  Why 365: the strategies are regime specialists; over a shorter window a strategy whose regime was absent has few days
  in a position and its volatility would move with the regime's comings and goings; a year holds the regimes of a year,
  and is the length rule 4 already calls comparable (365 days). Why 90: a quarter, the warm-up step 9 already gives a
  coin (its first 90 days). Neither number is read on results.
- **The factor on a day:** for the strategies whose volatility is known that day, a reference volatility divided by
  its own; the reference is the one that keeps the sum of their weights equal to the sum of their rule 5 weights. A
  strategy whose volatility is unknown that day (its first months, or never in a position over the year) keeps
  factor 1 (rule 5's weight). No cap (none was asked).
- **Why this cannot leak:** the weight applied to day d's return (earned by the position held at the close of d-1)
  uses only returns of days up to d-1, all known at the close of d-1.

## Expected outcomes (written before the proofs)
| # | Outcome | Meaning |
|---|---|---|
| 1 | The cards' tests pass with the pinned environment (pandas 2.3.3), with new tests for each rule | the change breaks nothing the tests cover |
| 2 | Changes 1 and 2 only (rule 5 as today), on v7's 122 candidates: exactly the portfolio measured in conversation (15 strategies; Sharpe 2.16; worst fall 6.6 %; +80.1 % a year at a 20 % fall; weak w12, w18, w21, w28, w30, w31; beats v7 at equal risk in 29 of 32 windows) | the code does what the operator decided on the numbers the operator saw |
| 3 | A difference in (2) | a difference of definition between the script and the code (said, with which is right by the card) |
| 4 | Change 3 alone on v7's 19: a lower worst fall and a higher return at a 20 % fall than v7, but a smaller gain than the picture's whole-backtest volatility (+66.2 %): between +60.8 % and +66 % | weights read on the past only are noisier than the lookahead ones |
| 5 | v8 (all three): Sharpe above 2.16, worst fall under 6.6 %, return at a 20 % fall above +80.1 %, beating v7 in more windows than (2) | the two levers add up |
| 5' | (the alternative) v8 at a 20 % fall below (2)'s +80.1 % | weights by risk on the past do not help the strict portfolio: said, not hidden |
| 6 | Some factors far above 1 (rarely trading strategies have a low volatility counted on all their days) | to read: the largest factor and the strategy it belongs to |

## Method
`runs/combine_rules_admission_weights/proof.py` (output `proof.json`, `windows.csv`), pinned environment: the 122
candidates of v7's `portfolio.json`, the register as on the branch; `update.select` and `update.measure` (the new code),
nothing written in `portfolios/`; windows, weak windows and falling-market windows as the pictures read them
(`analyse_portfolio.periods`, the 14 falling windows fixed from v7's `periods.csv`; the return of a window at each
portfolio's own whole-period 20 %-fall scale).

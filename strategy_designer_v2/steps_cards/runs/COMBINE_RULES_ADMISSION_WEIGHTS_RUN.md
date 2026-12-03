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

## During the run
- One existing test changed: `test_not_ready_when_it_earns_less_than_holding` used a book at half the coin's move,
  which loses in one box of its hand-made coins and is no longer admitted (rule 2 per box); replaced by a small gain in
  wide noise that earns in each box and stays under holding (seed 36, said in the test). The hand-made common records
  of `test_update.py` and `test_addition.py` now carry `step5: confirmed`.
- `analyse_portfolio.py`, `final_test.py`, `addition.py` apply the same weights as step 10 (`update.applied`): a
  version with `weight_rule` by day, one without at its fixed weights.
- Added after reading the proof (not in the method written before): `diagnose.py` (`diagnose.json`), why change 3
  lowers the return at equal risk.

## Reading
(2026-12-02; `combine_rules_admission_weights/proof.json`, `windows.csv`, `diagnose.json`.) Return at equal risk: the
yearly return when the daily returns are scaled to a 20 % worst fall. Falling windows: the 14 where holding returns
below -10 % (w7 w8 w9 w12 w17-w21 w23 w26 w28 w30 w31), mean window return at each portfolio's own 20 %-fall scale.

| # | Proof | Result |
|---|---|---|
| 1 | The cards' tests (pinned environment, pandas 2.3.3) | **299 passed** (294 + 5 new: not confirmed on the common record is left out; a losing box keeps a strategy out; the volatility of a day reads only the days before; the factor equalises risk and keeps rule 5's sum; a version carries `weight_rule`, an older one is measured as built) |
| 2 | Changes 1 and 2, rule 5 fixed | **identical** to the portfolio measured in conversation: 15 strategies; Sharpe 2.161; worst fall 6.57 %; +80.07 % at a 20 % fall; weak w12 w18 w21 w28 w30 w31; beats v7 at equal risk in 29 of 32 windows. v7 rebuilt from its stored weights: Sharpe 2.068 and weak windows as published |
| 3 | A difference | none |
| 4, 5, 6 | Change 3 | **5' happened**: the risk factor lowers the return at equal risk, a lot (below) |

| Portfolio | Strategies | Sharpe | Worst fall | Yearly | At a 20 % fall | Weak windows | Falling / other windows (equal risk) | Windows below 0 | Beats v7 (of 32) |
|---|---|---|---|---|---|---|---|---|---|
| v7 (published) | 19 | 2.07 | 7.2 % | +18.4 % | +60.8 % | 7: w12 w18 w21 w28 w30 w31 w32 | +3.6 % / +30.0 % | 4 | - |
| changes 1+2 (rule 5 fixed) | 15 | 2.16 | 6.6 % | +21.6 % | **+80.1 %** | 6: w12 w18 w21 w28 w30 w31 | +5.2 % / +38.0 % | 4 | **29** |
| **v8** (changes 1+2+3) | 15 | 2.06 | 4.7 % | +8.8 % | +42.4 % | 5: w2 w4 w23 w28 w30 | +8.6 % / +16.3 % | 5 | 15 |
| v7 + change 3 alone | 19 | 1.85 | 5.7 % | +7.1 % | +27.6 % | 6: w2 w4 w21 w23 w28 w30 | +5.7 % / +11.1 % | 5 | 12 |
All four ready by step 11 (holding 1.06). The weights' sum is rule 5's on every day (v8: 1.9694; v7 + change 3: 1.9608).

**v8's strategies** (rule 5 weight; mean weight by day with the factor): 077-01.b1 choppy-agitated-width-graded-rebound
0.333 (0.63); 074-01.b1.d2 run-break-fade-steep-slide, short, 0.2 (0.26); 026-04 ... heavy-weekend-falls-continue (1h)
0.2 (0.48); 031-01.g1.g1.g1.g3 volatile-down-day-next-day-rebound 0.125 (0.07); 067-02.b1.b1.d3 calm-choppy-month-rise
0.111 (0.07); at 0.1 each: 030-03 ...heavy-volume-bottom-close-rebound (0.08), 092-01 long-run-pause-continues (0.04),
031-01...thursday-rise-into-weekend (0.04), 031-01.g1 weekly-gains-carry-into-saturday (0.07), 032-01 calm-chop-
continuation-lean (0.02), 001-01 high-rsi-trend-continuation (0.02), 018-05 plunge-in-uptrend-rebounds (0.02), 011-01
...rising-volatility (0.04), 011-01 ...turbulent-weekend-fall-rebound (0.07), 026-03 saturday-continuation-with-weekly-
trend (0.07). Left out of the 122: 21 by step 5 on the common record, 12 by a losing box, 74 by rule 4.
The factors run from 0.001 to 22.9 (v8: 0.003 for 001-01 to 17.5 for 067-02); 36 % of book-days below 1/3, 3.6 % above 3.

**Why change 3 costs** (`diagnose.json`):
| Weights | v7: at a 20 % fall | changes 1+2: at a 20 % fall |
|---|---|---|
| rule 5 fixed | +60.8 % | +80.1 % |
| the picture's form (1 / volatility, whole backtest: lookahead) | +66.2 % (the picture's number, reproduced) | +59.2 % |
| rule 5 x factor, whole backtest (lookahead) | +56.0 % | +61.1 % |
| rule 5 x factor, the past 365 days (the rule built) | +27.6 % | +42.4 % |
- **The volatility, counted on every day, measures how rarely a strategy trades, not the risk of its positions.** A
  strategy flat most days has a small volatility and gets a large factor: 026-04 (a position on 7 % of its days) and
  077-01.b1 (14 %) take most of the money (mean weights 0.48 and 0.63), the strategies in a position nearly every day
  (001-01 88 %, 032-01 99 %) about 0.02. So the money goes to a few rare traders: the worst fall drops (4.7 %), the
  return drops more.
- **Even with lookahead, on the 15 of changes 1+2 no form of risk weight helps** (+59 to +61 % against +80 %); on v7
  only the picture's form helped (+66 %). The picture's gain did not carry to the admitted set.
- **Read on the past, it is worse still**: a specialist whose regime was absent for a year has almost no volatility,
  then trades at a factor up to 23 when its regime returns.

## Step back
- **Changes 1 and 2 do what was decided**, and on these records (in-sample: they were read on the same data) they are
  the better portfolio: +80.1 % against +60.8 % at equal risk, 29 of 32 windows, and they keep the working short
  (074-01) and the weekend shorts.
- **Change 3, as defined, defeats its own purpose**: "contribute about the same risk" is not what it measures, because
  a day without a position counts as a day without risk. It halves the return at equal risk. **I recommend not
  adopting it as defined**: keep rule 5 fixed (changes 1 and 2) for v8, and park the risk factor.
- **The aspect to investigate next (not built, the operator's call):** the definition of "a strategy's risk". The
  standard one for a strategy that trades only sometimes is the volatility of its returns **on its days in a position**
  (the risk of one of its positions), not on all days. It must be defined and fixed before it is measured, and judged
  on data it was not chosen on (next steps A22's frame), because three weightings have now been read on these records.
- **Untested:** any of this on the unseen or final coins; the volatility on days in a position; a factor with a cap;
  windows other than 365 days (not tried, by rule).

## What changes elsewhere
- **v1 to v7 are not rebuilt.** A version without `weight_rule` in its `portfolio.json` is measured at its fixed
  weights by `update.py --measure-again`, `final_test.py` and the analysis: their outputs do not move.
- **`addition.py`** (A8) now builds its two portfolios by the new rules 2 and 5: a reading made before and one made
  after are not comparable.
- **`update.py` at its next call** writes nothing: the candidate list is v7's (122), and step 10 builds a version only
  when the list changes. **To publish v8 without hand-editing** (when the operator decides): one general addition to
  step 10, "a new version when the list of candidates **or the rules** change", the rules named in `portfolio.json`
  (`weight_rule` exists; a `rules` field naming rule 2's form would be added): v7 has neither, so the next call writes
  v8 and its analysis. Not built (not asked). If change 3 is parked, `build` measures with `risk=False` (one line) and
  `weight_rule` names rule 5 fixed.

## After the operator's go (2026-12-02, relayed by the designer)
**Decided:** changes 1 and 2 kept; change 3 parked (the reason and the measures in the card's decisions); step 10 builds
a version when the candidates **or the rules** change, each version recording its rules; v8 published by the workflow,
not by hand (the designer runs `update.py` after the merge).

**Built:**
- **Change 3 parked: its code removed**, not switched off. A future risk weight would read a different volatility (on
  the days in a position), so this code would not come back in one line; git keeps it (commit `5ebf0b88501`). Reverted
  with it: the weights by day in `analyse_portfolio.py`, `final_test.py`, `addition.py`, `common/contribution.md`, the
  analysis card. `proof.py` and `diagnose.py` call the removed functions: they run only at `5ebf0b88501`, their outputs
  are the record.
- **The rules in force:** `RULES` in `update.py`, one line per rule with its parameters (read from the constants:
  rule 1's 10 %, rule 4's 0.6 and 365 days); written in each version's `portfolio.json` (`rules`). A version without it
  (v1 to v7) is read as `RULES_BEFORE` (rule 2 on the pool of its boxes). Defined in the card ("The rules in force").
- One caller fixed: `common/target_box.py` read `last_list()` as a pair (it now also gives the rules); found by the
  full suite (1 failure), fixed by taking the version's name only.

| # | Proof | Result |
|---|---|---|
| 1 | The cards' tests (pinned environment) | **298 passed** after the caller's fix (294 + 2 for rule 2 + 2 for the rules trigger; the 3 risk-factor tests removed with the code) |
| 2 | Step 10 itself (`update.update()`) on a **copy** of `portfolios/` (`proof_update.py`, `proof_update.json`) | **v8 built because the rules changed** (122 candidates, v7's list): the same 15 strategies, largest weight difference 0.0; Sharpe 2.161 (holding 1.058), worst fall 6.57 %, +80.07 % a year at a 20 % fall (scale 3.154), ready. Its INDEX line: `\| v8 \| … \| 122 \| 15 \| 2.161 (1.058) \| +80.1% (x 3.154) \| ready \| not made \|` |
| 3 | A second call, nothing changed | **writes nothing**: "the list of candidates (122) and the rules are those of v8: no new version" |
| 4 | The real `portfolios/` | untouched (git status clean there); the analysis of v8 not run (the designer's `update.py` call runs it) |

**What changes elsewhere, now:** v1 to v7 not rebuilt, their measures unchanged (fixed weights, as before). The next
`update.py` call on the branch writes v8 and its analysis (the rules changed), then nothing until the candidates or the
rules change again. `addition.py` builds with rule 2's new form: its readings before and after are not comparable.
Every later change of a rule's parameter (for example rule 4's provisional 0.6 after A22) builds a version by itself.

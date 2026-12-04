# Test: the direction read on bar-picking money instead of the drift (2026-12-04; written before the measure)

**The operator (2026-12-04):** today's need is the money a full position on a box's side earns on **all** the box's
bars (the drift); our strategies earn by **choosing** bars (the rebound after a fall), money the need never sees; that
is why money left does not predict where useful strategies come from. Asked of a session by the designer's session.
TEST ONLY: nothing adopted, no option added to a helper, nothing in `trading-bot/`, no new version, the final coins
never read, the sealed holdout never opened, no model call, no backtest (finished records only). Scripts and outputs:
`test_direction_bar_picking/`, pinned venv `/home/user/venv`, branch `test-direction-bar-picking`.

## Purpose
Does a box's **bar-picking money left**, read on windows 1-18, predict which box's candidates help v9 on windows 19-32
better than today's money left (box level +0.12 at the cut, +0.12 mean over the rolling cuts,
`NIGHT_TEST_ADMISSION_SHARPE_DIRECTION_RUN.md`)? Does it persist (today's: a box's money left at a cut against its
money left on the next 4 windows, mean rho +0.01)? Which box would the loop target first under each?

## The business definition (one rule for every box and side, every bar size)
**A box's bar-picking money** is what the simplest fixed way of *choosing* bars on the box's side earns on the
portfolio's coin-days in the box, net of costs. "Choosing a bar" by the most common thing our strategies react to: the
previous bar's move compared with the coin's usual move. Two fixed rules, the mirror of each other, on each side:
| Rule | Long side | Short side |
|---|---|---|
| **Against the move** (rebound) | hold long for one bar after a bar that fell by more than its usual move | hold short for one bar after a bar that rose by more than its usual move |
| **With the move** (follow-through) | hold long for one bar after a bar that rose by more than its usual move | hold short for one bar after a bar that fell by more than its usual move |
- **The usual move:** the standard deviation of the coin's bar returns over its previous 30 bars (at the daily bar
  size of the need: 30 days). Threshold: 1 usual move. Fixed before reading, never tuned.
- **A box's bar-picking money = the better of the two rules there**, in points, counted as the need is (each picked
  coin-day's return signed by the side, less the coin's round-trip cost from `cost_model.yaml`'s
  `round_trip_cost_bps`, charged on every picked bar; divided by the day's number of coins; summed). **Why the
  better of two, not one:** a strategy can take a box's money by either reaction; one rule alone would call a
  follow-through box empty. Why not more rules: every added rule adds choice on the same data (the better of many is
  luck). Both rules are shown beside.
- **The supply** is unchanged (the portfolio's contributions in the box, `direction.md`). **Bar-picking money left =
  bar-picking money - supply.**
- **The upper bound, for scale only:** perfect picking, every coin-day of the box held on the side only when it rose
  on that side, before costs (`NIGHT_LONG_SHORT_MIX_RUN.md`: 350-1,230 points per side).
- **A coin-day's box**: as the need (the coin's daily regime at the previous close). Bar size: daily, the need's.
- **Why this cannot leak:** a coin-day's pick reads the previous day's close-to-close return and the 30 days before
  it, all closed before the day's return is earned; the regime is read at the previous close; the cost is a constant.
  The whole reading is after the fact, and nothing here is read by a step, a rule or a run.

## Method (fixed before reading)
1. The table per box on v9 and v13, every window: need, bar-picking money (each rule, the better), perfect picking,
   supply, today's money left, bar-picking money left; each version's first box under each.
2. The judgement, as the loop-aim and recent-years tests, same candidates (`night_loop_aim/q2c_candidates.csv`, 114
   candidates added alone to v9 at their rule-5 weight), same gains, same shuffles (2000):
   - (a) **at the cut** (window 18): each box's score read on windows 1-18, against its candidates' mean gain on
     19-32 (Sharpe, and yearly at a 20 % fall), 8 boxes; candidate level beside;
   - (b) **rolling cuts** t = 12 to 28: the score read on windows up to t, against the candidates' mean Sharpe gain on
     the windows after t; mean rho, cuts above 0, how often the first box (holding candidates) was the best after;
   - (c) **persistence**: the score at t against the score on t+1..t+4 (12 boxes), mean rho, cuts above 0.
   Today's money left is recomputed in the same script, so both readings meet the same days and candidates.

## Expected outcomes
| # | Outcome | Shown by | What it would mean | Recommendation |
|---|---|---|---|---|
| P1 | Bar-picking money left predicts better than today's: box-level rho above today's at the cut and on most rolling cuts, and it persists (persistence mean rho clearly above 0, say 0.3) | 2(a)-(c) | the drift was the fault; choosing bars is where the money is | adopt as the direction's rule (operator's go), with its build and proof |
| P2 | It persists but does not predict the candidates' gain | 2(c) vs 2(a)-(b) | the money is real and stable, but a candidate's help to v9 is not "money in its box" (its correlation with v9 decides, `NIGHT_LOOP_AIM_RUN.md`) | reject as the aim; next aspect: the judge (aim at what the portfolio lacks at equal risk, not at money) |
| P3 | Neither persists nor predicts (rho about 0, unstable across cuts) | 2(a)-(c) | money of any kind read by box is not where useful strategies come from on 8 boxes | reject; step back to the next aspect named in the reading |
With 8 boxes, a box-level rho of +0.2 at one cut is about 30 % luck: only a difference that holds on most rolling
cuts counts.

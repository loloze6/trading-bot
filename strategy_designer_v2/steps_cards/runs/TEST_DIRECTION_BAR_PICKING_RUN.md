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

## Results (read after the measure; `test_direction_bar_picking/`: `bar_picking.py`, `boxes_v9.csv`, `boxes_v13.csv`, `judgement.json`, `rolling.csv`, `log.txt`)
**Check first:** today's money left recomputed here gives the recent-years test's figures exactly (at the cut -0.10 /
+0.12; rolling mean +0.12, 12 of 17 cuts; persistence +0.01, 6 of 17): same days, same candidates, same method.

### 1. The boxes, every window (points; v9; v13 differs by under 4 points in any box, `boxes_v13.csv`)
| Box | Need (drift) | Against the move | With the move | Bar-picking (better) | Perfect picking (scale) | Supply | Money left today | Bar-picking money left |
|---|---|---|---|---|---|---|---|---|
| rising calm long | +105.1 | +1.1 | +45.8 | +45.8 | 643 | 39.5 | +65.6 | +6.3 |
| rising agitated long | +200.5 | +29.5 | +38.3 | +38.3 | 1,232 | 33.9 | **+166.6** | +4.4 |
| choppy calm long | +50.2 | +24.6 | +3.4 | +24.6 | 630 | 21.4 | +28.9 | +3.2 |
| choppy agitated long | +77.1 | +29.5 | -16.1 | +29.5 | 423 | 20.0 | +57.1 | **+9.5** |
| falling calm long | -1.1 | +13.0 | +14.7 | +14.7 | 1,177 | 21.5 | -22.7 | -6.9 |
| falling agitated long | +72.7 | +6.8 | -11.9 | +6.8 | 512 | 6.0 | +66.7 | +0.8 |
| choppy agitated short | -77.1 | +6.5 | -37.6 | +6.5 | 346 | -0.8 | -76.3 | +7.2 |
| falling agitated short | -72.7 | -0.9 | -16.6 | -0.9 | 439 | -1.1 | -71.6 | +0.2 |
| rising calm / rising agitated / choppy calm / falling calm short | -105 / -200 / -50 / +1 | -69 / -66 / -25 / -51 | -17 / -51 / -44 / -51 | -17 / -51 / -25 / -51 | 537 / 1,032 / 580 / 1,178 | about 0 to 11 | -104 / -199 / -52 / -10 | -16 / -50 / -26 / -62 |
The rules pick 12 % (long) and 14 % (short) of coin-days. **What it shows:** the simple picking rules take 1 to 7 % of
perfect picking, and **the portfolio already takes about as much as they do in every long box**: bar-picking money
left is between -7 and +10 points everywhere (today's: -199 to +167). On the short side, picking the rebound does not
pay after costs except in choppy agitated (+6.5). First box, v9 and v13 alike: **today rising agitated long (+166.6);
bar-picking choppy agitated long (+9.5)**. The two orders agree moderately (rho +0.48 on v9, +0.43 on v13).

### 2. The judgement (v9, the 114 candidates)
| | Today's money left | Bar-picking money left |
|---|---|---|
| (a) At the cut (read on w1-18): first box holding candidates | rising agitated long (42 candidates, mean Sharpe gain on 19-32 -0.025) | **choppy calm long** (7 candidates, -0.004; the best box by the yearly at a 20 % fall, +0.006) |
| (a) Box level (8 boxes): rho with mean Sharpe gain / yearly at a 20 % fall | -0.10 (luck 60 %) / +0.12 (41 %) | -0.05 (55 %) / +0.26 (28 %) |
| (a) Candidate level (114): Sharpe / yearly | +0.35 / +0.37 | +0.32 / +0.33 |
| (b) Rolling cuts 12-28: mean box-level rho; cuts above 0 | +0.12; 12 of 17 | **+0.13; 10 of 17** (-0.05 to -0.31 at cuts 12-18, +0.12 to +0.76 at 19-28) |
| (b) Its first box was the best box after | 3 of 17 | 5 of 17 |
| (b) Mean Sharpe gain of the first box's candidates after | -0.010 | -0.005 |
| (b) First box over the cuts | rising agitated long 17 of 17 | choppy calm long 12, rising calm long 4, rising agitated long 1 |
| (c) Persistence: score at t against score on t+1..t+4 (12 boxes), mean rho; cuts above 0 | +0.01; 6 of 17 | **+0.23; 13 of 17** |

**Which outcome happened: none cleanly; closest to P3, with part of P2.** It does not predict better (box level +0.13
against +0.12, fewer cuts above 0; the late cuts' high rho sit on 4 to 13 windows after the cut, and the early cuts are
all negative). It persists more than the drift (+0.23, 13 of 17) but below the 0.3 set before the measure. Its one
practical gain is the box it chooses: it leaves rising agitated long (the bull drift, whose 42 candidates lowered v9's
Sharpe) for choppy calm long, whose candidates cost less (mean -0.005 against -0.010 over the cuts): a smaller loss,
not a gain, on 7 candidates.

## Step back
- **The money itself was measured: the drift was not the only fault.** Read as bar-picking, almost no box has money
  left (every long box within ±10 points): the portfolio already takes what a simple picker takes. A score whose
  boxes differ by a few points cannot rank 12 boxes; any order it gives is noise of a few strategies.
- **The aspects, word by word.** Measured: the money (drift: no; bar-picking: no better), the days read (all windows,
  recent half, last 14: no), the failed tries (no sign change), the residual at equal risk (unstable, rho -0.01
  between halves). **Not measured: the unit of the direction, the box.** 81 of the 114 candidates sit in two boxes
  (42 and 39) and every reading is judged on 8 boxes, where one cut's luck at rho +0.2 is about 30 %; what does
  predict a candidate's help (its own correlation with v9, rho -0.38) is a property of the strategy, not of its box.

## Recommendation
**Reject** bar-picking money as the direction's rule (not adopted; nothing to remove: no option was built). Not
"refine": a richer family of picking rules would raise the money in every box together and leave the differences
inside a few points, while adding choice on the same data. **Next aspect to test: the unit of the direction.** On the
same 114-candidate table (no rebuild, no model call): how much of the candidates' gain on 19-32 is explained by their
box, by their kind of idea (`idea_category`'s source of return and horizon), and by their correlation with v9 read on
1-18 (a variance split, and the out-of-sample rank of each). If the box explains little and the kind or the
correlation explains more, the direction should name a kind and a "low correlation with the portfolio" aim rather than
a box; if nothing explains it, the judge (one 14-window half) is the next aspect.

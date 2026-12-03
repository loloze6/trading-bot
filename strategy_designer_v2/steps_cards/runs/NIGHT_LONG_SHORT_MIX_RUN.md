# Night: v8's long/short mix, and why the direction offers no short box

Date: 2026-12-03 to 2026-12-04 (night, unattended), asked by the designer's session for the operator. **Measure
only:** readings of finished records (v8's 15 strategies, their common records on the 25 portfolio coins); no
backtest, no model call, no rule changed, nothing in `trading-bot/`, nothing written in
`orchestration/combine/portfolios/`; the final coins and `final_tests/` are never read. Scripts and outputs:
`night_long_short_mix/`, run with the pinned venv (`/home/user/venv`) on branch `night-measure-long-short-mix`.

## Purpose (written before measuring)
**A. The long/short mix.** Business definition, in plain words: v8 holds 15 strategies; on each coin and day, each
strategy is either long, short or out. **v8's long sleeve** is the part of the portfolio's money made by the
strategies' long positions; **its short sleeve** the part made by their short positions (a strategy that trades both
sides gives to both sleeves). Question: if the short sleeve were run at k times its size (k = 0, 0.5, 1 = v8, 1.5, 2,
3), the long sleeve unchanged, and the whole portfolio then scaled to the risk the operator accepts (a 20 % worst
fall), would it earn more, and would a mix chosen on the first half of the period still be better on the second?
Or is the short sleeve insurance: it pays in falling markets and costs in the others, with no net gain?

**B. Why tonight's direction offered only 5 boxes, all long.** v8's direction (need minus supply on every window,
divided by 1 + failed tries) ranks 5 boxes above 0, all long; the research loop's free slots stayed empty. Read box by
box why each short box scores no money left, and say whether that is the money (the portfolio truly lacks nothing
there) or a property of the definition.

## What is measured (fixed before measuring)
- **A coin-day's side for a strategy**: the sign of its position at the previous close (as the contributions and the
  boxes read it: `analyse_portfolio.record_coin_days`, `prev_position`). Long: its return that day goes to the long
  sleeve; short: to the short sleeve; flat at the previous close (a position opened and maybe closed within the day,
  or costs): to neither, left unscaled, its size reported.
- **The portfolio at mix k**: on each coin-day, the sum over the strategies of weight x (long return + k x short
  return + the rest), then the mean over the coins of that day (rule 6, as `combine.per_coin`); k = 1 must give v8
  exactly (Sharpe 2.161, +80.1 % at a 20 % fall).
- **For each k**: Sharpe, yearly return, worst fall, yearly return at a 20 % worst fall (and its scale), weak windows
  (step 6's rule read on a window, `period.md`), the mean window return at equal risk in the **falling windows**
  (holding below -10 % over the window) and in the others.
- **The time-split guard** (`BOX_RULES_TIME_TEST_RUN.md`'s halves: windows 1 to 18, then 19 to 32): k chosen on the
  first half (the best return at a 20 % fall among the six), judged on the second against k = 1 (v8): the second
  half's Sharpe and return at a 20 % fall, and the windows where the chosen k beats v8 at equal risk, with the luck
  figure (the chance of at least that many wins of 14 by a coin toss). Two readings of the scale on the second half:
  each portfolio's scale read on the second half (as the earlier time tests), and, stricter, the scale read on the
  first half and carried over.
- **B**: for each of the 12 boxes: need, supply, score, failed tries, ranked score (the direction's numbers, from
  `portfolio_analysis/v8/direction.json` and `common/target_box.py`); and beside them, for reading only: the
  market's mean return in the box (the sign of the drift), the money a perfect short or long would have taken there
  (the sum of the coin-days' falls, or rises), and what the short sleeve earned there.

## Expected outcomes (written before measuring)
| # | Outcome | Meaning | Recommendation it leads to |
|---|---|---|---|
| A1 | a k other than 1 gives a clearly higher return at a 20 % fall on the whole period, and the k chosen on the first half beats v8 on the second in clearly more than half the windows (luck under 10 %), with a higher second-half return at a 20 % fall | a fixed mix other than v8's holds across time | propose that mix to the operator, as a portfolio-level choice (topic 44), judged once more on data not used |
| A2 | larger k: better falling windows, worse others; the return at a 20 % fall about flat, or the chosen k not holding on the second half (windows about half and half, or luck above 10 %) | the short sleeve is insurance: it pays in falls and costs otherwise; no net gain at equal risk | none (v8's mix stays); say what insurance costs, for the operator's choice |
| A3 | k = 1 about the best already, the curve flat around it | v8's mix is already about right | none |
Expected whatever the outcome: the falling windows' mean rises with k (RULE5's finding: the shorts paid in every
falling window), the others' falls; k = 0 (long only) has more weak windows than v8.

| # | Outcome for B | Meaning |
|---|---|---|
| B1 | a short box's need is minus the long box's need of the same regime, so it is negative wherever the coins drifted up there over every window; a short sleeve that earns there (supply above need) shows the need is not the money a short strategy can take | a property of the definition: the need is a passive benchmark (a full position held on every day of the box), not the money left to a strategy that picks its days |
| B2 | the short boxes' need is near the money a short could take, and the portfolio takes it | the money: nothing is lacking on the short side |
Expected: B1 (by construction need(short) = -need(long) in each regime; the drift is up in every regime but falling
calm, `direction.md`).

# The part `regime`: its proof

(`../helper/parts/regime.py`; definition `common/replay.md`; the frame `../helper/replay.py`. Expected outcomes
written and committed before any proof run, 2026-12-10.)

## What was measured before writing this (the current state)
- **The inputs on disk:** the live file `trading-bot/portfolios/v8_24coins/portfolio.json` names `research_version`
  v8; `orchestration/combine/portfolios/v8/portfolio.json` lists the 122 candidates combine read; all 122 are in the
  register and have a common record (`04_backtest/<run>/common/backtests/<id>/chart_bars.csv.gz`). Inputs: "built from".
- **No common record holds the regime columns** (0 of 122 chart files): every reader (the box reader,
  `boxes.day_regimes` → `regime.with_columns`) computes the labels in memory by `regime.bar_states` (the standard
  method, the record's bar size). So "the labels equal the records' columns" is checked two ways (E1 below).
- **The live file is not today's admission.** v8 was built on 2026-12-02 under rule 2 "its return above 0 in each of
  its boxes" (v8's `rules`); rule 2 is now "not shown to lose: t above -2" (2026-12-06, topic 63). A probe of today's
  code (`update.select` on the 122 common records, 106 s) gives 16 strategies: the live 15 and 028-04
  (`night4_volumehour_run__028-04...quiet-dip-in-uptrend-recovers_1h`, out of v8 for returns -0.00021, -0.00034,
  -0.000006 in three boxes, whose t are -0.22, -0.42, -0.01), and so weights 1/11 instead of 1/10 in the long boxes.
- **regime.py's functions take no "history" argument.** `coin_regime`, `bar_states` take a `method`: its lengths in
  days (`trend`: `mean` 200, `hold` 20; `agitation`: `swing` 90, `year` 365, `hold` 20). The history a label needs
  (220 and 475 days, `history_bars`) is not a setting: it follows from those lengths (each rolling window needs its
  full length). A shorter history can only be had by shorter windows, which relabel every day, not only the days
  without a label.
- **H008's setting** (`reasoning/plan_test/first_20261210_run/H008.json`): only the 16,172 days without a label change,
  "regime.py computed with each of its lookbacks capped at the days the coin has"; every labelled day keeps its label.
  That is a rule regime.py does not hold (a window shorter than its length on the first days only).
- **The 16,172** is the comparison's count (`reasoning/comparison/helper/compare.py`, `coin_regime_prev`): the live
  book's (day, coin) pairs whose daily regime at the previous close is `unknown`. `unknown` is two states
  (`common/regime.md`): "regime not ready" (history short) and "regime unknown" (the swing crossed its median within 20
  days). Only the first is about history.

## The part as built
- **Setting:** the regime method's lengths regime.py takes, flat, in days: `trend_mean`, `trend_hold`,
  `agitation_swing`, `agitation_year`, `agitation_hold` (any not given: today's). A key `history` (or any other) is
  refused: the part says why and stops (rule 1 of the card).
- **What runs:** for each input book, its common record's coin-days (`lib.coin_days`, the reader the box reader
  calls), cut to `chosen_on`, relabelled by `regime.bar_states(coin, the record's bar, method)` and `regime.states_at`,
  written to a scratch folder as a chart file; then combine's own `update.select` (rules 1, 2, 4, 5: `boxes.table`,
  `combine.choose`, `combine.related_on`) on those records, unchanged. Today's decisions: the same at today's method.

## Expected outcomes (before running)
**Proof 1, today reproduced (full period, today's method):**
- E1a: the part's labels equal what the readers read today (`regime.with_columns`) on every coin-day of the 122
  records: 0 differing.
- E1b: on the 15 held books' research records that hold the columns in their bars, `regime.bar_states` (today's
  method) equals the stored `regime_trend` and `regime_agitation`: 0 differing bars.
- E2: the part's admission equals today's code (`update.select` on the records as they are): the same 16 strategies,
  the same weights to the last digit, the same left-out lines.
- E3: against the live file: **not equal**, by exactly one strategy entering (028-04) and the weights it changes (13
  weights differ), explained by rule 2's change after v8. Nothing else differs.

**Proof 2, H008 through `replay.py`:** the spec with `setting: {"history": ...}` stops with the reason (no result
file, no verdict). Measured beside it: of the live book's 16,172 coin-days without a label, how many are "not ready"
(history short) and how many "unknown" (settled history, swing unsettled). Expected: both counts above 0 (only the
first could be reached by any history setting).

**Proof 3, the part on a setting regime.py takes (not H008: every day relabelled):** `agitation_year` 365, band 243,
365, 548 (a length), chosen on 2016-01-01 to 2021-12-31, judge part from 2022, through `replay.py`.
- E4: at 365 the replayed decisions equal today's on the same days (no strategy changes).
- E5: coin-days without a label among the inputs, on the chosen days: fewer at 243 than today, more at 548.
- E6: the frame gives a verdict and the judge's rows; no prediction on who leaves.
- E7: the whole proof under 15 minutes.

## What was found
(after the runs)

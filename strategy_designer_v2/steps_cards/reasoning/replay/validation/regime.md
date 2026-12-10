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

## What was found (2026-12-10, runs at about 13:20 Paris)
| Expected | Found | Held |
|---|---|---|
| E1a labels at today's lengths = what readers read, 122 records | 0 coin-days differing | yes |
| E1b `bar_states` = columns step 4 stored | the 15 held books' research records are **not on this machine**; instead 15 records drawn among the 105 on disk whose chart holds the columns (all daily): 371,949 bars, **0 differing** | yes, on a substitute |
| E2 part's admission = today's code (`update.select`) | same 16 strategies, same weights (exact floats), same left-out lines | yes |
| E3 against the live file | not equal: 028-04 enters, 12 weights differ (1/10 → 1/11, 1/8 → 1/9, 1/9 → 1/10), none leaves | yes, except I expected 13 weights to differ: the 13th was 028-04's own weight, which has no live weight |
| Proof 2: H008 stops | `replay.py` exits with the reason (`regime/H008_stop.txt`), no result, no verdict | yes |
| Proof 2: the 16,172 split | reproduced exactly (the live book's day-coin pairs, the label at the previous close): **6,984 not ready** (history under 475 days; 1,490 of them also lack the trend's 220), **9,188 unknown** (history enough, swing unsettled) | yes: 57 % of H008's days are not about history at all |
| E4 at 365, replayed = today on the chosen days | no decision differs | yes |
| E5 unlabelled coin-days of the inputs, 2016-2021 (122 records, every coin-day) | 243: 557,183; 365 (today): 629,095; 548: 760,001. Held 15 only: 73,761 / 83,375 / 101,158 | yes |
| E6 verdict and rows | **does not help**, decided at 243 (see the reading: the base is confounded) | ran |
| E7 under 15 min | 326 s for the whole spec (check included) | yes |
The same spec run twice gives the same file except `seconds` (the second run on the final code, with SETTINGS: 321 s).

**Who changes (decisions chosen on 2016-2021, `regime/agitation_year_result.json`):**
| Setting (agitation year) | History needed | Admitted | Changes against today on the same days |
|---|---|---|---|
| 243 | 353 days | 17 | 067-02 (choppy-month rise) **enters** (1/9); 077-01's weight 0.2 → 0.333; 026-03's 0.0909 → 0.0833 |
| 365 (today) | 475 | 16 | none |
| 548 | 658 | 16 | 077-01 0.2 → 0.1; 026-03 0.0909 → 0.0833 |
No held strategy leaves at any setting.

**The judge's rows** (return at the accepted fall, all years / judge part from 2022):
| Row | All years | Judge part | Worst fall at the factors |
|---|---|---|---|
| none (the live file's weights) | 46.7 % | 26.2 % | 21.4 % |
| 243 | 37.5 % | 21.8 % | 21.4 % |
| 365 (= today's decisions on 2016-2021) | 34.9 % | 18.7 % | 21.7 % |
| 548 | 34.7 % | 18.8 % | 21.7 % |

## Reading
- **H008 was not replayed.** Its setting (only the days without a label change) is not a setting regime.py takes.
  And 9,188 of its 16,172 days are "regime unknown" (swing unsettled), which no history would label. What it would
  take: an argument in regime.py (a minimum history given to the rolling windows of `trend_age` and `swing_rank`,
  carried through `coin_regime` and `bar_states`): the operator's change.
- **The verdict "does not help" says nothing about the setting.** The frame's base row is the live file's weights.
  The 365 row is today's lengths with the decision made on 2016-2021 only, and it already lies 11.8 points under the
  base. The gap comes from three things, not from the setting: rule 2 changed after v8, the decision is cut to
  2016-2021 (on those days 005-02 enters and 067-02 leaves), and the judge's book holds only the live 15 columns
  (028-04's and 005-02's weights are dropped silently, so the weights no longer sum as chosen). Against its own today
  row (365), 243 is higher on both parts (+2.6 points all years, +3.1 points on the judge part). The rule did not
  judge that comparison.
- **For the designer (the frame, not this part):** compare a part's settings with the part's own decisions at today's
  setting on `chosen_on` (the band's centre), not with the live file. Also say which weighted strategies the judge's
  book does not hold.

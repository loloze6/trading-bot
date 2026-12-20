# C1220: closing the data mechanism (branch `c1220-mechanism`)

## State
2026-12-20 23:40 UTC: started. Branch `c1220-mechanism` from the working branch `ccr-6624e33e-aakrpv` (`3f5178604f8`).

## The need (re-read at each stage)
**"Make the live trading (the portfolio and its coins) stronger: a higher yearly return at the accepted worst fall, on
years not used to choose."** This task's part: one standard way for the bot to take any data, so that a strategy never
decides on a value it does not have, and never reads a value before it was published.

## The task (the designer, 2026-12-20 23:11, on the operator's go)
1. **Topic 77** (decided by the operator: "0 gives wrong decisions silently; no value gives no decision, visibly"):
   a transform or component that lacks its history gives no value, never 0; the strategy opens nothing new on that
   bar, as during warm-up; each such bar is counted in one standard place.
2. **D6** (agreed by the operator, with his caution: "some aux data timeframe could be different from hourly or
   daily"): a series coarser than the bar (any frequency against any bar) is read from its declared publication time
   and kept until its next value; a series finer than the bar keeps today's aggregation. One declaration per series
   (its frequency, its publication delay), the same in backtest and live.
3. This record, business terms first; one message to the designer with the commits.

## Expected outcomes (written before the build)
1. Topic 77: on every config whose history is never short, the same files (v8's strategies and a named sample); on
   the configs where it was short (the lending run's 2 plans, night6_indecision 031-02.g1.b1), bars that read 0 before
   are now held and counted; the bot suite passes.
2. D6: a daily series on hourly bars shows each value from its publication hour on, never before (a cut test); every
   existing feed's runs give the same files.

## Topic 77: no value, never 0 (built 2026-12-21 00:00 to 00:45 UTC)
**Where the rule sits** (one rule: a value a decision reads that lacks its history, or has none, is no value):
- `registry.apply_transform_pipeline`: a history op (identity, percentile, zscore, ratio_to_mean, ema, standardise) with
  fewer values than its minimum (`transform_min_periods`) gives NaN; an empty history too (before: 0.0, or the op on a
  shorter history). `standardise` short of its `min_periods`: NaN (before: 0.0).
- The strategy engine: a component not ready gives NaN (before: 0.0); block regimes (no config uses them) likewise.
- `MainStrategy.generate_signals`: once the strategy has been ready, a bar where it is not (e.g. after a gap reset its
  history) gives NaN (before: 0.0, which closed the position). Before it has ever been ready (the warm-up): unchanged.
- The regime detector: a veto, a rule's condition or a regime score that reads no value makes the classification
  unknown (three-valued: a condition set already false stays false); the regime stays as it was and the strategy's
  forecast is NaN. Its readiness now includes its vetoes' history needs (and its required bars), so the warm-up covers
  them.
- A NaN forecast already had one standard path (CUL-274, 2026-10-01): the bot keeps its position (no new decision; the
  risk controls and gap tiers still apply) and counts the bar in `metrics.json` "nan_forecast" (bars, by symbol, 20
  samples). That is the one place the count lives.

**Proof** (`c1220_mechanism/proof_rerun.py`, `proof_short_v8_sample.json`; step 4's exact call in the code before the
change and after, windows 2021-01 to 04 and 2023-01 to 04, BTCUSD at each strategy's bar):
| Set | Cases | Same files | Changed |
|---|---|---|---|
| v8 (the 15 distinct strategies of the v8 portfolios) | 15 | 15 (0 files differ) | 0 |
| sample (10 plans drawn from step 3's configs reading no feed, seed "c1220 topic 77", named in the json) | 10 | 10 | 0 |
| short (the configs whose history was short) | 4 | 3 (the lending run's 2 plans, night6 031-02.g1.b1: already full at the window's start since the veto fix `f047643c781`) | 1: night6_yearlow 031-02.b1.b2.b2 |
Bars held for no value in these 29 cases: 0 (the warm-up covers every history). A case listed with folders "only after"
(7 of 29) is the engine's own run-folder name (its time to the second and the config's hash): two windows of a run
finishing in the same second share a folder in the tree before; their `protocol_summary.json` (every window's figures)
is identical.

**The one change, explained:** night6_yearlow 031-02.b1.b2.b2 (BTC 1d) has a veto standardised over 365 days with
`min_periods` 91. Before, its history at the window's start was shorter than 91, standardise gave 0, and the veto
"below 10" fired: **90 of 120 bars** in "mean reversion" in the 2023 window, 26 trades (-39.1 %). Now the warm-up covers
the veto's 92 values: 3 bars of 120 in "mean reversion", 0 and 2 trades. The earlier result was made on silent zeros;
the idea was rejected at step 6 and is in no portfolio.

**Bot suite:** 1,977 passed, 8 skipped, 0 failed. Tests that pinned "0 when short" now pin "no value" (each with the
reason): `test_standardise_op.py` (3), `test_history_op_readiness.py` (4), `test_e060_block_standardisation.py`
(NaN-aware comparisons, the warm-up test renamed), `test_vol_target_transform.py`, `test_signed_power_op.py`. The rule's
own tests: `tests/test_no_value_rule.py` (6).

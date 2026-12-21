# C1220: closing the data mechanism (branch `c1220-mechanism`)

## State
2026-12-21 00:40 UTC: done. Two commits on `c1220-mechanism` (from the working branch `3f5178604f8`): topic 77
`03650fe41e0`, D6 `624d6879841`; each alone, each with its proof. Nothing running. For the designer's review, then his
merge into the working branch; master is the operator's.

## For the operator
**What each rule does, in plain words**
| Rule | Before | Now |
|---|---|---|
| **No value, never 0** (topic 77) | when a measure did not yet have the history it needs (a 90-day average with 20 days of data), it gave 0, and the strategy decided on that 0: a filter "below its average" was then always true | it gives **no value**: the strategy opens nothing new on that bar (it keeps its position, as during the warm-up), and the bar is counted in the run's record (`metrics.json`, "nan_forecast"). The warm-up now also waits for the history the regime filters need |
| **A slower series on a faster bar** (D6) | a daily series (a day's volume) was refused on hourly or 4-hour bars | each value is read **from the moment it is published** (its time + the period it covers + its delay) and kept until the next one: on hourly bars, day D's volume from the hour closing at midnight to the end of the next day. Any period against any bar (a week on daily bars works the same) |

**The wiring, in three lines**
```
a series' rows ──(published at stamp + period + delay)──▶ the bar grid: finer than the bar summed, coarser read from publication ──▶ the guard: no row before its bar's close
   ──▶ the bar's columns ──▶ the components and their transforms (short of history: no value) ──▶ the regime filters and the strategy
   ──▶ the forecast (no value: the bot holds and counts the bar) ──▶ the order
```

**The proof (counts)**
| | Same files | Changed, and why |
|---|---|---|
| Topic 77 | v8's 15 strategies, 10 plans drawn at random, 3 of the 4 short cases: 28 of 29 | 1: night6 031-02.b1.b2.b2, whose old result was made on silent zeros (its filter fired on 90 of 120 days; now 3) |
| D6 | every existing feed strategy (funding 1d and 1h, the other coins, lending, yields) and v8's 15: 20 of 20 | none; new: a daily count on hourly bars runs (refused before): 2,880 of 2,880 bars read the day ended by their close |
| Suites | bot: 2,017 passed, 0 failed; cards: 674 passed, 5 failed: the same 5 fail on the base code (portfolio book 2, judge 1, part sizing 2: reference files of the live book), so none is from this work | |

**The risk**
- Topic 77 changes a result only where a measure read too short a history (measured: 1 config in 30, none in v8).
  Live: a strategy that stops being ready after it was (e.g. a gap reset its history) now keeps its position instead
  of closing it; the gap rules still close on a large gap.
- D6 changes nothing that ran (those feeds were refused before). The four components of daily series still count
  their period in bars, so they stay "daily bars only" (as step 1 and 2 read it) until they count in days: the next
  step, not built.

**The decision for the operator:** merge the two commits (each can be taken alone). Next, if wanted: the components
of daily series counting in days, so the hourly strategies can use them.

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

## Topic 77: no value, never 0 (built 2026-12-20 23:15 to 2026-12-21 00:00 UTC)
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

## D6: a series coarser than the bar (built 2026-12-20 23:50 to 2026-12-21 00:05 UTC)
**The declarations (already one per series, now with one meaning).** `FEED_WINDOW_SECONDS`: the period one row covers
(a day for a daily count; 0 for a level read at an instant). `FEED_DELAY_SECONDS`: its publication delay. A row is
published at **stamp + window + delay**. Written in `feed_registry.py` and `data/ADDING_A_FEED.md`.

**The rule** (`DataManager._feed_on_grid`, new branch `_coarser_on_grid`; the one transform of a backtest's pre-merge
and of a live run's pushed rows):
- window longer than the bar (a day on 1h or 4h bars, a week on daily bars: any period against any shorter bar): each
  row goes to the first bar that closes at or after its publication, as a bar reads its own candle at its close, and
  is kept until the next row: a count (`fill` 'none') at most one period (a period without a row: empty), a level
  (`fill` 'carry_forward') until a new row;
- window shorter than the bar or equal to it: today's buckets and aggregation, unchanged;
- the per-bar attach re-checks each grid row against its own bar (`_attached_window`: one bar for a coarser series).

**Why this can't leak:** a row's value covers [stamp, stamp + window) and is known at stamp + window + delay; the first
bar given it closes at or after that time, never before; the causality guard checks every row on the grid against its
own bar. The canary (a feature equal to the next bar's return, declared honestly with a two-bar window) is now read at
the close of that next bar, where it is that bar's own past return: it gives no edge (within the noise band), and every
bar reads its own return, never its next (`test_aux_feed_causality_canary.py`).

**Proof:**
| What | Result | Where |
|---|---|---|
| Publication: each day's row of the perpetual's buying volume, its open interest and Binance's taker volume, on 1h and 4h bars, 2024-01 to 02 | first read by the bar closing at the day's end, by every bar of the next day, by no bar before: 6 of 6 cases, 45+ days each | `tests/test_coarser_series.py` |
| Cut test on 1h and 4h bars, every feed read from outside (15 feeds, the daily counts included) | cutting a file at D changes no bar closing at or before D: 30 of 30 | same |
| A count with a missing day | that day's bars empty, never the day before; the last row kept one period, no more | same |
| Live reads a coarser series as the backtest does (rows pushed as published) | the same value on every hourly bar of 5 days | same |
| A real run reading a daily count on hourly bars (the perpetual's buying share, BTC 1h, 2023-01 to 04) | the code before refuses it (`AuxFeedCausalityError`); now it runs, 123 trades; **2,880 of 2,880** hourly bars read the day ended by their close, the value changes only on the bar closing at 00:00 (120 of 120) | `c1220_mechanism/proof_coarser.json`, `reads_perp_day_1h.json` |
| Same files, every existing feed's runs (funding 1d and 1h, the other coins, the lending rate, the yields) and v8's 15 strategies | 20 of 20 the same (0 files differ) | `c1220_mechanism/proof_feeds_v8.json` |
| Bot suite | 2,017 passed, 8 skipped, 0 failed | |
Tests that pinned the refusal now pin the publication rule: the canary (above), `test_funding_feed_local_read.py` (a
day's taker volume on hourly bars), `test_whale_lt_imbalance_component.py` (a two-bar window read from its end).

**Not built (the next step, for the operator):** the components of daily series (`PerpBuyShareComponent`,
`LiquidationShareComponent`, `OpenInterestChangeComponent`, `TakerBuyShareComponent`) count their `period` in bars. On
hourly bars a daily value repeats on 24 bars, so `period` 7 would mean 7 hours of one day. They stay documented "daily
bars only" (their docstrings and `common/data_available.md`, which step 1 and 2 read), so no idea is written on them at
1h or 4h until they count in the series' own rows (the `<feed>_stamp` design, `extra_series.md` 4b). A monthly series
has no fixed number of seconds: none exists today; it would need its own declaration.

## Reading: which expected outcome happened
1. Topic 77: **as expected on the same files** (v8's 15, the 10 sampled, 0 files differ). **Not as written on the short
   cases:** I expected their short bars to be held and counted; instead the warm-up now covers the regime filters'
   history, so 0 bars were held in the 29 runs, and 3 of the 4 short cases were already full at the window's start
   (since the veto fix of 2026-12-18). The fourth, night6 031-02.b1.b2.b2, changed: its old result came from silent
   zeros. The "held and counted" path is proven by its tests (`test_no_value_rule.py`), not by a real run.
2. D6: **as expected**: each value from its publication hour, never before (the cut and publication tests, 1h and 4h);
   every existing feed's runs the same files.

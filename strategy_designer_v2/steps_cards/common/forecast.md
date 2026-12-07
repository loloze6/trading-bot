How a strategy config turns its components into a forecast, and so into a position. Given to step 3 (which writes the
config) and step 5 (which checks the backtest against its plan); written after step 5 judged correct backtests a
mismatch by guessing what `standardise` does (the step 5 mismatch analysis, 2026-11-17). From the engine's code
(`trading-bot/strategies/strategy_engine.py`, `registry.py`), 2026-11-17.

**In one line:** at each bar's close, each component gives a raw value; its transforms turn it into a value on the
forecast scale; the regime's forecast is the weighted mean of those values, clipped to -20..+20; the position is that
forecast divided by 10, scaled by the coin's volatility.

1. **The regime.** The regime detector chooses the bar's regime. A regime with no strategy (`null`) gives forecast 0
   (flat) on its bars.
2. **A component's raw value** at bar t: what the component computes from the bars up to t (the catalogue's "exact
   output"). Recorded as `debug_info.components.<id>.last_history_value`.
3. **Its transforms**, in order, on the component's past raw values. The one every config uses first:
   - `standardise`: value(t) x 10 / (the mean of the absolute values of its last `window` raw values, bar t left out),
     capped at -20..+20; 0 until `min_periods` past values exist, and 0 when that mean is 0.
   - **It scales; it does not centre.** The sign is kept: a component that is always negative (the distance below a
     high) stays always negative after it, about -10 on average; one always positive (a volume ratio, a share) stays
     always positive, about +10. A constant (`BuyAndHoldStrategy`, +10) stays +10.
   - So "above its usual level" is not what `standardise` gives. A component's sign after it is its raw sign.
   - **The scale, measured** (operator, 2026-12-07; F9, `../runs/F9_FORECAST_SCALE_RUN.md`): the forecast is meant to
     average 10, in absolute value, on the bars the strategy speaks (capped at 20). Target 10 gives that only for a
     component that speaks on every bar; one that is 0 on most bars averages far below its size when it speaks, and
     sits at the cap. With step 3's `--scale measured`, the code sets each component's target from the plan's research
     data so that the forecast averages 10 there (`../03_test_plan/card.md`, "The forecast's scale"); the model's
     guessed targets are dropped.
   The value after all its transforms is recorded as `debug_info.components.<id>.post_pipeline_value`.
4. **The forecast** = the sum of (weight x value after transforms) over the regime's components, divided by the sum of
   the weights, clipped to -20..+20. Its sign is the sign of that weighted mean, so it depends on the components' sizes,
   not only on their signs: the mean of an always-negative component (about -10) and an always-positive one (about
   +10) is near 0, and its sign flips from bar to bar.
5. **Centring on a usual level** needs an offset: a constant (`BuyAndHoldStrategy`, standardised: +10, or -10 with
   `negate`) of the opposite sign, at the same weight as the measure:
   - an always-positive measure (a volume ratio) + the constant at -10: the forecast is positive when the measure is
     larger than its past mean size (heavier than usual), negative when smaller;
   - an always-negative measure (the distance below the high) + the constant at +10: positive when it is smaller in
     size than its past mean (nearer the high than usual), negative when larger.
   A check of the forecast's sign uses the values after transforms (`post_pipeline_value`), or rebuilds them exactly
   as above from the raw values (`last_history_value`): never the raw value plus the constant.
6. **The position** (`postRebalance_current_allocation`) = forecast / 10 x (the target volatility / the coin's realised
   volatility), capped; a trade too small to matter is skipped, so the position can keep its previous sign for a few
   bars after the forecast changes sign.
7. **The holding period** (operator, 2026-11-19 and 20; topics 30 and 34; code `trading-bot/core/holding_period.py`). An
   idea claims a move over its horizon ("it rises over the next 24 hours"), so each bet it makes is held for that
   horizon: `strategies.min_holding_bars` = the idea's horizon in bars. **A bet is a rise of the forecast itself, on its
   own side, of at least the band** (`min_allocation_change`, 2 forecast points by default: a smaller rise is noise),
   measured from the forecast's lowest level on that side since its last bet (from 0 after a flat or a change of side).
   Its size is the rise's share of that bar's sized position; the sizing alone (volatility) never makes a bet. A long
   book does not go below the sum of its long bets still within their horizon (at most its position); a short book,
   symmetrically; with no bet held on its side, nothing is held, so a book can turn from long to short in one bar. A
   rise, or a new position, is bought at once; a fall is sold only as far as the bets still within their horizon allow.
   Example (horizon 3 bars): asked 10, 5, 15, then 0: holds 10, 10, 15, then 10 (the rise of 10 at the third bar is
   still held). A forced flat
   (the risk gate, a large data gap) is never held. The horizon is the idea's own, never a value chosen from the data
   (a longer hold also collects the market's drift). Why: on hourly bars, books that followed the forecast every hour
   held a 24-hour idea for 1 hour, or re-sized every hour, and paid their costs without earning the move (topic 30: 0.3 to 4.6 bps earned per unit traded, against about 10 of cost).
8. **The gap rule: what a book does when bars are missing** (operator, 2026-10-01, and 2026-11-18 and 19; topic 18;
   code `trading-bot/core/launcher.py`, `default_gap_policy`, and `core/trading_bot.py`, `_classify_gap_tier`; each
   window's `manifest.json` records it, `config.gap_rule`). A coin's file can lack bars (Kraken leaves out the hours
   without a trade, an exchange stops). A hole is measured in bars missed, and one rule applies on every bar size:
   - **up to one day** (1 bar on daily bars, 6 on 4h, 24 on 1h): ignored, the bars are read as they are;
   - **longer than a day but shorter than the strategy's warm-up**: the book keeps its position but takes no new
     position until a full warm-up of real bars has passed;
   - **as long as the warm-up or longer**: the book is forced flat, the strategy warms up again, and trades once warm.
   A forced flat is never held (point 7). Missing bars are never filled in (the indicator fill is off). Example: on
   hourly bars with a 720-bar warm-up, a hole of 10 hours is ignored, one of 3 days stops new positions for 720 real
   bars, one of 40 days flattens the book. Why this can't leak: the rule reads only the bars already seen (the gap is
   known when the next bar arrives).

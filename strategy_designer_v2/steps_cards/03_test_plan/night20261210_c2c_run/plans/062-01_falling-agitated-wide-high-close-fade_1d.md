---
idea: 062-01_falling-agitated-wide-high-close-fade
brief: 062_falling-agitated-wide-high-close-fade
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 9b3430d1596d
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, agitated market, a day closing high in its range on a range wide against its 20-day average -> kept: the regime line confines the book, and the product is computed exactly as close location × range / 20-day mean range.
- Comparison: the day's range against its average daily range over the past 20 days -> kept: the base is the 20-day mean high-low range, today's bar included.
- Outcome: the coin falls over the next day, more as the product grows -> kept: a short over 1 bar, sized by the product.
- Verdict transfer: yes: the forecast is the idea's own product inside its own regime, held for its one-day horizon.
Forecast: The forecast uses `BreakoutInMeanRangesComponent` with period 1, base_period 20, side "above", high_current 1, base_exclude_current 0, source "high" and extreme "low". This computes (close − low) / mean(high − low over the last 20 days), which is the close's location in the day's range times the day's range over its 20-day mean: the idea's product. The value is standardised against its own past 60 values and then negated. The forecast is therefore never positive (short only) and is 0 only when the close sits at the day's low. The short grows linearly as the close rises toward the high and as the day widens against its average. The code adds the falling-agitated regime; outside it the book is flat.
Config: 062-01_falling-agitated-wide-high-close-fade_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 1 bar
- Main measure: On regime bars where the position is short, take the position's next-bar gain before costs minus the same position times the coin's mean daily return over all windows; this removes what holding the coin's drift would earn. Report the mean of this excess gain and its t, with each day's cases summed into one.
- Supporting check: On the same bars, split the raw product (`last_history_value`) into thirds. The next-day return minus the coin's mean daily return must be lower in the top third than in the bottom third (Welch t ≤ −1).
- Confirm: The mean excess gain is above 0 with t ≥ 2, and the supporting check passes.
- Reject: The mean excess gain is below 0 with t ≤ −2: high closes on wide days are followed by rises beyond the coin's drift.
- Inconclusive: Any t between −2 and 2, or a confirming main measure with a failed check, is inconclusive. So is a sample of fewer than 100 distinct days with a short position in the regime.

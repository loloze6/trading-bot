---
idea: 103-03_wide-down-day-rebound
brief: 103_rising-agitated-wide-day-either-way
data-instruments: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 2566d61df44e
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising agitated market, a day that closes below its open -> adapted: the regime comes from the header, and the down day is a detector rule (open-to-close drop above 0), so the book is flat on every other day.
- Comparison: the day's high-to-low range against the coin's average daily range over the past 20 days -> adapted: graded as the day's range over the 20-day mean range, minus 1, long only above the average (the 20 days include the day itself).
- Outcome: the coin rises over the next 5 days, more after a wider day -> kept: the long is held 5 bars and sized by the width.
- Verdict transfer: yes: the book is long only on down days in the regime, sized by range width, and held 5 days, so its 5-day gains confirm or reject the idea as written.
Forecast: The forecast is computed only on days that close below their open (`BarBodySizeComponent` "drop" on the open above 0). On every other day the book is flat. On a down day the indicator is `MeanBarRangeRatioComponent` with `short_period` 1, `long_period` 20, "absolute" and "expansion". It reads the day's range over the mean range of the last 20 days, minus 1. It is standardised over 60 bars and clipped at 0. The forecast is therefore 0 when the day is no wider than the average, positive when it is wider, and larger the wider the day. It is never negative (long only).
Config: 103-03_wide-down-day-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: A case is a forecast rise of at least 2 points, taken once per non-overlapping 5-bar grid cell. For each case, the coin's 5-bar return from the signal close minus its normal 5-bar drift (holding the coin, all windows). The measure is the mean of that excess return, before costs, with its t computed on cases grouped by day.
- Supporting check: On the same cases, the mean excess return of the cases with a forecast above the cases' median, minus that of the cases below it, is above 0 (the rise grows with width).
- Confirm: Mean excess 5-bar return above 0 with t ≥ 2, and the supporting check passes.
- Reject: Mean excess 5-bar return below 0 with t ≤ -2.
- Inconclusive: Any t between -2 and 2, or a confirming t with the supporting check failing. Fewer than 30 case-days in total is inconclusive whatever the t.

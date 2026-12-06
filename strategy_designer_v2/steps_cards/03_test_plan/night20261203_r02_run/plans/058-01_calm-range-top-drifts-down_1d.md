---
idea: 058-01_calm-range-top-drifts-down
brief: 058_choppy-calm-range-edge-reversion
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 645c671bd521
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the close sits near the top of its 20-day high-low range, in a choppy, calm market -> adapted: graded by where the close sits between the range's middle and its top; the choppy calm regime is kept by the regime step 3's code adds.
- Comparison: closes nearer the top against closes further from it -> kept: the short position grows from zero at the middle to its largest at the top.
- Outcome: the coin falls over the next 5 days, and falls more the nearer the close is to the top -> kept: the short is held 5 bars.
- Verdict transfer: yes: the forecast is the idea's top-of-range nearness, inside its regime, judged on the next 5 days' fall.
Forecast: One indicator, `DonchianBreakoutComponent` with period 20, source high_low and form position, reads where today's close sits in the 20-day high-low range. It runs from -20 at the low to +20 at the high and is 0 at the middle. It is standardised over its past 60 values (min_periods 20), negated, then clipped at a maximum of 0. The forecast is therefore 0 when the close is at or below the range's middle. Above the middle it is negative, a short position. The short grows steadily as the close nears the top of the range and is at its largest at the top. Step 3's code keeps the book flat outside choppy calm bars.
Config: 058-01_calm-range-top-drifts-down_1d_config.json
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: - Cases: the bars of each window's non-overlapping 5-bar grid where the forecast is below 0. - Per case: the forecast / 10 times the coin's 5-bar return from that close, minus the coin's mean 5-bar return over all its windows. - Measured: the mean of this value over the cases, with its ordinary t.
- Supporting check: - On the same cases, split them in thirds by the forecast's size. - The strongest third (nearest the top) must have a mean excess 5-bar return below that of the weakest third (Welch difference, strongest minus weakest, below 0).
- Confirm: - The main measure's mean is above 0 with t ≥ 2. - The supporting check's difference is below 0.
- Reject: - The main measure's mean is below 0 with t ≤ -2.
- Inconclusive: - Any other result: a t between -2 and 2, or a confirming t whose supporting check fails. - Also inconclusive with fewer than 30 grid cases in total.

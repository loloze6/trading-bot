---
idea: 091-02_up-run-gain-given-back
brief: 091_downtrend-up-bar-run-fades
data-instruments: BCH, ETH, XMR, AAVE, GRT, DOGE, FIL, TRX, BTC, ADA, ZEC, INJ
data-bar: 4h
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 6273076d1c09
regime-method: old-state (the market profile's changing state, before 2026-11-30)
---
Fidelity:
- Situation: in a falling market, an unbroken run of consecutive rising 4h bars, and its total gain -> kept: the falling profile is added by code; the run's gain from its start, counted in the coin's usual one-bar moves, is 0 off a run.
- Comparison: larger run gain against smaller run gain -> adapted: graded, so the short grows with the run's gain.
- Outcome: the coin falls over the next three days, more after larger gains -> kept: short, held 18 bars.
- Verdict transfer: yes: the forecast is the run's gain in the falling profile, so a fall that grows with it confirms the idea and a rise that grows with it rejects it.
Forecast: One component, `DownStreakLossInUsualMovesComponent` with `side` "up", `base` "start", `window` 180 and `max_bars` 180. Its value is the gain of the current run of higher closes, from the close before the run to now, divided by the mean absolute 4h move of the last 180 bars (30 days). It is 0 on any bar that did not close up. It is standardised against its own past 181 values (min_periods 45) and negated. The forecast is therefore 0 off a run and negative during one, and the short grows with the run's total gain, up to the cap of -20. It is never positive (short only). There is no regime condition of its own: code adds the falling profile.
Config: 091-02_up-run-gain-given-back_4h_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling (the idea): no position outside it, by step 3's code (common/market_profile.md)
Criterion:
- Horizon: 18 bars
- Main measure: The cases are bars with a negative forecast, on the 18-bar grid of each window. For each case, take the coin's 18-bar forward return minus the coin's mean 18-bar return over all windows. The measure is the slope of that excess return on the forecast's size (|forecast|), with its t (cases of one day taken together).
- Supporting check: The mean unusual move of the cases in the short direction (minus the excess return) is above 0.
- Confirm: The slope has t ≤ -2 (larger runs are followed by larger falls than drift), and the supporting check passes.
- Reject: The slope has t ≥ +2, or the mean unusual move in the short direction has t ≤ -2 (the cases rise more than the coin's drift).
- Inconclusive: Any other result, including a slope with |t| < 2. At least 100 cases on at least 30 distinct days are required; fewer is inconclusive.

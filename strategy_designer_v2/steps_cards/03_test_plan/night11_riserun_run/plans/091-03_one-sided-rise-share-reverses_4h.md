---
idea: 091-03_one-sided-rise-share-reverses
brief: 091_downtrend-up-bar-run-fades
data-instruments: BCH, ETH, XMR, AAVE, GRT, DOGE, FIL, TRX, BTC, ADA, ZEC, INJ
data-bar: 4h
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: d0296c609f21
regime-method: old-state (the market profile's changing state, before 2026-11-30)
---
Fidelity:
- Situation: in a falling market, the coin rose over the past day -> kept: the falling market comes from the `falling` profile, and a 6-bar net rise is required, with the value 0 otherwise.
- Comparison: the share of rising 4h bars in that rise, with up bars unbroken versus down bars mixed in -> kept: the share of up bars over the 6 bars, graded in steps of 1/6.
- Outcome: the price falls over the next three days, more when the share is larger -> kept: a short position, sized by the share and held 18 bars.
- Verdict transfer: yes: the forecast measures exactly the share of up bars in a rising day, inside the falling profile, and bets short over 3 days.
Forecast: The forecast uses one component, `UpBarShareOfRiseComponent` with period 6 (one day of 4h bars). It reads the number of up-closing bars among the last 6, divided by 6, when the close is above its level 6 bars ago, and 0 otherwise. It is standardised against its own past 60 values (min_periods 20), then negated. It is therefore never positive. It is 0 when the past day did not rise. It is negative inside a rising day, and larger in size the more of that day's bars closed up, up to the -20 cap. The profile code adds the `falling` profile and keeps the book flat outside it. This makes the book short-only, as the brief asks.
Config: 091-03_one-sided-rise-share-reverses_4h_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling (the idea): no position outside it, by step 3's code (common/market_profile.md)
Criterion:
- Horizon: 18 bars
- Main measure: A case is a bar of the non-overlapping 18-bar grid of each window with forecast < 0. For each case, take the coin's 18-bar forward return minus the coin's mean 18-bar return over all windows, with its sign flipped to the short direction. The measure is the mean of these values, with a t that sums the cases of one day together.
- Supporting check: Across the cases, the correlation between |forecast| and the short-direction excess return must be above 0.
- Confirm: The idea is confirmed when the mean short-direction excess return is above 0 with t ≥ 2 and the supporting correlation is above 0.
- Reject: The idea is rejected when the mean short-direction excess return has t ≤ -2, meaning the price rises more than its drift after these rises.
- Inconclusive: Any t between -2 and 2 is inconclusive. A t ≥ 2 with a correlation at or below 0 is also inconclusive. So is any result from fewer than 100 cases.

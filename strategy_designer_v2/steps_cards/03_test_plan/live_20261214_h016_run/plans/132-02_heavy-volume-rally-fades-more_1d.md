---
idea: 132-02_heavy-volume-rally-fades-more
brief: 132_choppy-agitated-heavy-rally-covering-fade
data-instruments: LTC, ETH, ZEC, AAVE, GRT, DOGE, ALGO, BTC, AVAX, ATOM, INJ, CRV
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: e74b78c625b8
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, agitated market, a day whose rise is large against the past 20 days' usual daily swing -> adapted: the regime comes from the header; "large rise" is a detector rule, the day's return at 2 or more 20-day standard deviations (the convention), held while it is true.
- Comparison: the fall is larger the heavier that day's volume against its 20-day average -> kept: the short size grows with that day's volume over its prior 20-day mean.
- Outcome: the price falls over the next 3 days -> kept: each short bet is held 3 daily bars.
- Verdict transfer: yes: the test shorts only after such rallies, sized by volume, over the idea's 3 days, so its result is the idea's result.
Forecast: The forecast is nonzero only on a day whose close-to-close rise is at least 2 standard deviations of the last 20 daily returns (`VolatilityScaledReturnComponent`, period 1, vol_period 20, used as a detector rule), and only inside the choppy agitated regime that code adds. On those days the forecast is short. Its size is that day's volume divided by the mean of the prior 20 days' volume (`VolumeRatioComponent`, period 20, exclude_current 1). This ratio is standardised against its own last 60 values (about -10 at the usual ratio, larger in size the heavier the day, capped at -20) and negated. It is never positive. It is zero on every other day, and the 3-bar holding period carries each bet through the next 3 days.
Config: 132-02_heavy-volume-rally-fades-more_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: Over the cases (short bets on a non-overlapping 3-bar grid per window), the mean of each coin's 3-day return after the signal bar minus that coin's normal 3-day drift over all windows, taken in the short direction (the unusual move). Its t is computed with the cases of one day summed together. All of this is before costs.
- Supporting check: Split the cases at the median volume ratio (`last_history_value`). The heavy half's mean unusual short-side move minus the light half's must be above 0.
- Confirm: The main measure has t of 2 or more over at least 30 cases, and the supporting check is above 0.
- Reject: The main measure has t of -2 or less over at least 30 cases, meaning sharp rallies are followed by rises beyond drift.
- Inconclusive: Any of these results neither confirms nor rejects: - the main t lies between -2 and 2; - the main t is 2 or more but the heavy-minus-light difference is 0 or below; - there are fewer than 30 cases.

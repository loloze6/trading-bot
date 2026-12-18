---
idea: 133-02_medium-lag-keeps-falling
brief: 133_relative-strength-carry-or-fade
data-instruments: LTC, ADA, XMR, INJ, GRT, DOGE, TRX, LDO, ATOM, DOT, FIL, XRP
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin's 14-day return has fallen below the average 14-day return of the other coins -> adapted: the coin's 14-day log move minus the market's, which is 11/12 of the gap to the others' average; graded by the gap and zero when the coin is not behind.
- Comparison: the average 14-day return of the other coins in its market -> kept: `CoinAgainstMarketComponent` reads the other coins of the run's list at the same bars.
- Outcome: the coin keeps falling over the next 14 days, more the wider the gap -> kept: a short held 14 bars, sized by the gap, judged against holding the coin.
- Verdict transfer: yes: the forecast is short only when the coin lags its market, larger as the lag widens, and is held for the idea's 14 days.
Forecast: One component, `CoinAgainstMarketComponent` with period 14. It gives the coin's 14-day log move minus the average 14-day log move of the run's coins (the coin included, so it is 11/12 of the gap to the other coins' average). It is standardised over its last 60 values (min 20), with target 10 and cap 20. It is then clipped at a maximum of 0, so the forecast is negative (short) only while the coin lags its market. It is 0 when the coin is level with or ahead of the market. Its size grows linearly with the gap: about -10 at a usual-sized lag, down to -20 at twice the usual lag or more.
Config: 133-02_medium-lag-keeps-falling_1d_config.json
Criterion:
- Horizon: 14 bars
- Main measure: The unusual move per case, averaged over the cases. - A case is a short signal: a fall of the forecast of at least 2 points, read once per 14-bar grid cell of each window. - The unusual move is the coin's 14-bar return from the signal's close, minus the coin's normal 14-bar drift over all windows, taken on the short side (a fall counts positive). - Its t uses the cases of one day summed together.
- Supporting check: Take the grid bars (positions 0, 14, 28, ... of each window) where the forecast is below 0. Regress the coin's 14-bar return minus its normal drift on the forecast. The check passes when the slope is positive, meaning that a deeper short forecast is followed by a larger fall.
- Confirm: The mean unusual move is above 0 with t ≥ 2, and the supporting check passes.
- Reject: The mean unusual move is below 0 with t ≤ -2, meaning lagging coins rose more than their normal drift over the next 14 days.
- Inconclusive: Either of these is inconclusive: - a t between -2 and 2; - a t ≥ 2 with a slope that is not positive. At least 30 distinct days with cases are required; with fewer, the result is inconclusive.

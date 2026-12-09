---
idea: 114-01_young-fall-keeps-falling
brief: 114_young-downtrend-keeps-sliding
data-instruments: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 77c3a6dd5fd7
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin in a falling state, so many days since that state began -> adapted: the falling state is the header's regime, and inside it the age is the run of closes below the 200-day mean, which starts 19 bars before the state is confirmed and is graded with no threshold.
- Comparison: young falling states against later weeks of the same state -> kept: the forecast is centred, short when the state is younger than usual and leaning long when older, so it compares young with old.
- Outcome: a larger fall over the next 20 days when the state is younger -> kept: the 20-day forward return is set against the age.
- Verdict transfer: yes: the test measures whether the 20-day return inside falling states rises with the state's age, which is the idea's claim in both directions.
Forecast: The forecast is built only inside the falling regime, which step 3's code adds. - The age. `MovingAverageAgeComponent` (`period` 200, `max_bars` 365) gives -n, where n is the number of days the close has stayed below its 200-day mean, capped at one year. It is standardised over the last 500 values and negated, so it reads +10·n/M. M is the coin's mean absolute age over those values. - The offset. A constant at -10 (`BuyAndHoldStrategy`, standardised then negated) is averaged in with equal weight. - The result. The forecast is 5·(n/M − 1). It is negative (short) when the falling state is younger than the coin's usual age, most negative at the state's start, and shrinks steadily toward 0 as the state ages. It turns slightly positive when the state is older than usual, at most about +5. It is graded with the age on every regime bar, and it is 0 outside the regime.
Config: 114-01_young-fall-keeps-falling_1d_config.json
Regime: falling (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 20 bars
- Main measure: The cases are the bars in the falling regime (`regime_trend` falling, forecast not 0) on each window's non-overlapping 20-bar grid. For each case, take the coin's 20-bar forward return minus the coin's mean 20-bar return over all its windows. Regress that excess return on the forecast and read the t of the slope, with cases on the same day summed together.
- Supporting check: none
- Confirm: The slope is positive (a more negative forecast, meaning a younger falling state, is followed by a lower excess return) with t ≥ 2 on at least 100 cases.
- Reject: The slope is negative with t ≤ -2 on at least 100 cases, meaning young falling states fall less than old ones.
- Inconclusive: A slope t between -2 and 2, or fewer than 100 grid cases in the falling regime.

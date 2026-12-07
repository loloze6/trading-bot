---
idea: 110-02_recovery-completeness-graded-rise
brief: 110_rising-agitated-fast-recovery-continues
data-instruments: BCH, ATOM, ZEC, LDO, FIL, DOGE, NEAR, CRV, ETH, GRT, AVAX, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 3583d10e2266
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a sharp fall over the last few days, with its low within the last 3 days, in a rising agitated market -> adapted: "after" becomes "while". The low must be one of the last 4 of 8 daily closes, and the 8-day closing range must be at least 4.5 usual daily moves (twice the usual 5-day move). Regime vetoes are added by code.
- Comparison: the share of that fall the close has won back -> kept: the close's position between the 8-day lowest and highest close, the high standing for the pre-fall level.
- Outcome: it rises more over the next 5 days the larger that share -> adapted: graded long, zero below half the fall regained, held 5 bars.
- Verdict transfer: yes: the forecast is the regained share inside the idea's own situation, and its 5-day outcome is judged directly.
Forecast: The forecast is active only on bars where two conditions hold. The lowest of the last 8 daily closes was made within the last 3 bars (`BarsSinceLowComponent` with period 8, max_bars 8, source close, at 5 or more). The 8-day closing range is at least 4.5 mean absolute daily moves of the last 30 days (`ClosingRangeInUsualMovesComponent` with period 8 and window 30). On every other bar the forecast is 0, and code adds the rising-agitated vetoes. Inside the situation, the forecast is `DonchianBreakoutComponent` (period 8, source close, sf 1): the close's position in the 8-day closing range, -1 at the low and +1 at the high, which is 2 x share regained - 1. It is standardised over 60 bars and clipped at 0, because the brief is long only. So it is 0 while less than half the fall is regained and grows linearly with the share up to full recovery, capped at 20.
Config: 110-02_recovery-completeness-graded-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The cases are bets: a rise of the forecast of at least 2 points, read once per non-overlapping 5-bar grid cell. For each case, take the coin's 5-bar return from the signal bar's close minus the coin's mean 5-bar return over all its windows. The measure is the mean of that excess return and its t, with the cases of one day taken together.
- Supporting check: Split the cases at the median forecast. The mean excess 5-bar return of the upper half minus that of the lower half must be above 0.
- Confirm: The mean excess return is positive with t >= 2 and the upper-minus-lower difference is above 0.
- Reject: The mean excess return is negative with t <= -2.
- Inconclusive: Any t between -2 and 2, or a confirming t with a difference at or below 0. Fewer than 30 cases, or cases on fewer than 30 distinct days, is inconclusive whatever the t.

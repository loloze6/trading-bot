---
idea: 102-02_intraday-fall-recovery-share
brief: 102_choppy-agitated-lower-wick-rebound
data-instruments: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: d47f1db0e1e9
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy agitated market, a day that fell sharply from its open to its low -> adapted: the regime is added by code; "sharply" is a detector rule of an open-to-low drop of at least 5 %, the catalogue's own example level, since neither the idea nor the brief gives a number.
- Comparison: after the same intraday fall, a close higher above the low against a close near the low -> kept: the close's height above the low as a share of the open-to-low fall.
- Outcome: a larger rise over the next 3 days -> kept: 3 bars held, and long only, as the brief says.
- Verdict transfer: yes: the test grades the same share of the fall won back, on the same sharp-fall days in the same regime, over the same 3 days.
Forecast: On a day whose open-to-low drop is at least 5 % (OpenToLowDropComponent), the forecast is the share of that fall the close won back, (close − low) / (open − low) (OpenRiseGivebackShareComponent, side "fall"). It is standardised over its past 60 values, so an average share reads about +10 and is capped at 20. It is clipped at 0, so it is long only. The forecast is near 0 for a close at the low, grows with the recovery, and is largest for a close back at or above the open. On every other day the forecast is 0, and each bet is held 3 bars.
Config: 102-02_intraday-fall-recovery-share_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: Take the cases, meaning bars with a forecast above 0 on the 3-bar grid of each window. For each case, compute the coin's 3-bar return minus the coin's mean 3-bar return over all windows. Regress that excess return on the forecast and read the slope's t, with the cases of one day summed into one.
- Supporting check: Over the same cases, the mean excess 3-bar return is above 0.
- Confirm: The slope's t is 2 or more and the mean excess return of the cases is above 0.
- Reject: The slope's t is −2 or less.
- Inconclusive: The slope's t is between −2 and 2, or the slope's t is 2 or more while the mean excess return is 0 or below. A result also needs at least 30 cases on separate days; with fewer cases it is inconclusive.

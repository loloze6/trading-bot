---
idea: 133-04_sustained-low-funding-beats-market
brief: 133_crowded-funding-unwinds
data-instruments: XRP, NEAR, ZEC, AAVE, FIL, DOGE, XMR, BCH, ATOM, LTC, INJ, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: untestable
catalogue: 075cdd6762cb
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: summed funding over the last 3 days sits below its usual level -> replaced: on 1d bars the feed carries only each day's last hourly rate, so a 3-day mean of three end-of-day prints stands in for the summed funding.
- Comparison: against the usual 3-day sum over the past 90 days -> adapted: the 3-day funding mean minus the 90-day funding mean, two standardised `FundingRateComponent`s, which is only roughly the same gap because each is scaled by its own past.
- Outcome: the coin's return beats the 25-coin market average over the next 7 days -> replaced: the book earns the coin's own return, not its return minus the 25-coin market's.
- Verdict transfer: no: the test would judge the coin's own move after a sampled funding reading, not its move against the market after its summed funding.
Reason: The outcome is the coin's return against the 25-coin market, and a config holds one coin. Its position gains on that coin's own price, so it cannot hold the short market side that relative performance needs. The situation also needs the summed 3-day funding, but on daily bars the feed gives only each day's last hourly rate.

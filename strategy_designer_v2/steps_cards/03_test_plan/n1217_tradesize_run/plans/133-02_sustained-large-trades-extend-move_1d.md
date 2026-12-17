---
idea: 133-02_sustained-large-trades-extend-move
brief: 133_large-trades-persist-crowd-reverts
data-instruments: BCH, DOT, ZEC, LDO, GRT, DOGE, TRX, AVAX, XRP, CRV, NEAR, FIL
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 075cdd6762cb
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a three-day move with average trade size above its own 30-day norm on each of those days -> kept: a regime veto on `AverageTradeSizeComponent` (`period` 1, `base_period` 30) above 0 for 3 bars in a row; the book is flat outside it.
- Comparison: the longer and higher the run of large average trades, the larger the continuation -> replaced: no component reads the run's length and height as the size of a bet signed by the move, so only the move's size could grade it.
- Outcome: the price continues the three-day move's direction over the next 5 days -> kept: the forecast's sign is the sign of the 3-day return, held 5 bars.
- Verdict transfer: no: grading by the move's size instead of the run's length and height leaves the idea's dose-response claim untested, so neither a confirm nor a reject would transfer.
Reason: The config averages components and cannot multiply them, so the direction of the three-day move cannot be scaled by the length and height of the large-trade run. No catalogue component outputs that signed, run-weighted reading. Everything it needs is in the coin's own bars and the `trade_count` feed.

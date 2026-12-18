---
idea: 135-01_laggards-catch-up-in-broad-rises
brief: 135_laggards-catch-up-when-coins-rise-together
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC
data-bar: 1d
data-period: folds A, B, C, D
outcome: untestable
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: most of the run's coins rose together over 10 days, and the coin is far behind the top third of other coins -> kept
- Comparison: the coin's next-5-day move against the leaders' next-5-day move, and broad rise against no broad rise -> replaced: by the coin's own return against holding it, since the leaders' later moves cannot be held or recorded
- Outcome: the laggard does better than the leaders over the next 5 days, more so for a larger gap -> replaced: by the coin's own 5-day rise
- Verdict transfer: no: a long laggard can gain while the leaders gain more, and can lose while beating falling leaders, so the book's result does not settle the idea.
Reason: The idea's outcome is the laggard's return relative to the leading coins over the next 5 days. A config trades only its own coin, so it cannot short the leaders, and the record holds no other coin's prices for measuring that relative return. Turning the outcome into the coin's own rise would replace what the idea claims.

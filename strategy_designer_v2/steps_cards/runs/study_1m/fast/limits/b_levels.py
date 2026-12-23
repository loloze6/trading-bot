"""Strategy B: a fast fall bought, a fast rise sold, at a price set beforehand (no signal but the distance).
  STUDY_CACHE=DIR VENV_PYTHON runs/study_1m/fast/limits/b_levels.py
Known before (so counted): the random entries of the simulator's test, 6 distances: at 2 and 3 usual moves they gained 28.8 and 36.7 bps before costs. Strategy A gained more the further its order waited.
RULES, written before any result of this file (2026-12-24):
- At each hour's close, on each coin, a purchase waits under the price and a sale above, for 60 minutes. Entry at the limit; out at market H hours after the decision; size 1/H of the coin's money each.
- The level: `k`: k usual hourly moves from the close, the usual move of the last 30 days (k = 2, 3, 4), H = 4 and 24 | `k fast`: the usual move of the last 24 hours (k = 2, 3), H = 4 |
  `low N`: the lowest price of the last N hours for the purchase, the highest for the sale (N = 24, 168), H = 4 and 24.
- 12 VARIANTS (6 + 2 + 4). With A (6) and the random ones (6): 24 tried. BAR: t >= 2.9 after costs on BOTH fills (a tick beyond; 20 bps beyond), still earning one hour late on both, Sharpe above 0 in 3 of the 4 years 2018 to 2021 on both.
- Also read, no bar: without the market's own move, purchases and sales apart.
- Expected: the gain grows with the distance; past lows gain less (everybody's orders wait there, and a new low goes on). WRONG if none passes.
Why this can't leak: closed hours only; the orders are live from the next minute."""
import numpy as np, pandas as pd, sim, book
def two(a, i, up, dn, H, on, size=None):
    n = len(i); ii = np.concatenate([i, i]); w = np.repeat([1., -1.], n); z = np.concatenate([on, on]) * (1 / H if size is None else size); return sim.orders(ii, w, z, np.concatenate([dn, up]), 60, ii + 60 * H)
def rule(a, kind, k, H):
    B = sim.bars(a); c = B["c"]; s = book.swing(c); on = np.isfinite(s) * 1.0
    if kind == "fast": s = pd.Series(np.log(c)).diff().rolling(24, min_periods=20).std().to_numpy()
    if kind == "low": up, dn = pd.Series(B["h"]).rolling(k).max().to_numpy(), pd.Series(B["l"]).rolling(k).min().to_numpy()
    else: up, dn = c * (1 + k * s), c * (1 - k * s)
    return two(a, B["i"], up, dn, H, on)
V = [("k", k, H) for H in (4, 24) for k in (2, 3, 4)] + [("fast", 2, 4), ("fast", 3, 4)] + [("low", n, H) for H in (4, 24) for n in (24, 168)]
if __name__ == "__main__": book.table([book.result(rule, f"B {v[0]} {v[1]} H{v[2]}", v, verbose=False)[0] for v in V])

"""How large a link appears with NO skill (asked by the study session after LATER.md)?   VENV_PYTHON later_noskill.py
Each book's later days = share of the market (as measured on its later days) x the market + the rest. NO SKILL: the average of the rest is set to 0 for every book; its months are drawn again, THE SAME for all books, so books that resemble each other stay alike (shared months, shared style). The market is kept as it was. 5,000 draws -> the links that market and shared luck alone give."""
import io, contextlib, numpy as np, pandas as pd
with contextlib.redirect_stdout(io.StringIO()): import later_links as K
from later_check import market
U, L, G, rho = K.U, K.L[K.U.key], K.G[K.U.key], K.rho; w = U.w.to_numpy(); M = L - G; E = G - G.mean(); rng = np.random.default_rng(20261227); N = 5000; S = 365 ** .5
print("market alone (no rest average, days as they were):", {m: round(rho(U[m].to_numpy(), ((M + E).mean() / (M + E).std() * S).to_numpy(), w), 2) for m in ("A", "B", "past")})
mo = E.index.to_period("M"); u = mo.unique(); e = np.array([np.nansum(E.to_numpy()[mo == q], 0) for q in u]); n = np.array([np.isfinite(E.to_numpy()[mo == q]).sum(0) for q in u]); sdL, sdG, mm = L.std().to_numpy(), G.std().to_numpy(), M.mean().to_numpy(); R = {k: [] for k in ("A", "B", "past", "past, market out")}
for _ in range(N):
    k = np.bincount(rng.integers(0, len(u), len(u)), minlength=len(u)); r = (k @ e) / (k @ n); y, g = (mm + r) / sdL * S, r / sdG * S
    for m in ("A", "B", "past"): R[m].append(rho(U[m].to_numpy(), y, w))
    R["past, market out"].append(rho(U.past.to_numpy(), g, w))
real = {m: rho(U[m].to_numpy(), U.later.to_numpy(), w) for m in ("A", "B", "past")} | {"past, market out": rho(U.past.to_numpy(), U.later_alpha.to_numpy(), w)}
for m, v in R.items(): v = np.array(v); print(f"{m:17s} real {real[m]:+.2f} | no skill: middle {np.median(v):+.2f}, spread {v.std():.2f}, 1 in 40 above {np.quantile(v, .975):+.2f}; draws at or above the real one {(v >= real[m]).mean():.4f}")

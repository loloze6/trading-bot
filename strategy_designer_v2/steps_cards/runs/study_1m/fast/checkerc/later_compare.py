"""After opening theirs: book by book, the plan's own t pooled or as its words ask, both errors together, first ideas against descendants (not in the plan: added after).   VENV_PYTHON later_compare.py"""
import io, contextlib, re, json, numpy as np, pandas as pd
with contextlib.redirect_stdout(io.StringIO()): import later_links as K
from later_check import grid
U, rho, rng = K.U, K.rho, K.rng; dr = pd.read_csv("/root/chk/later/draw.csv"); nm = {f"d{n:03d}": f"{r}__{i}" for n, r, i in zip(dr.n, dr.run, dr.id)}; U["k"] = [nm.get(k, k) for k in U.key]
T = pd.read_csv("/root/chk/sample_theirs.csv").set_index("key"); print("books in both", U.k.isin(T.index).sum(), "of", len(U), len(T)); T = T.reindex(U.k)
for a, b in (("A", "A"), ("B", "B"), ("avg", "avg"), ("slp", "slp"), ("own", "own"), ("past", "past Sharpe"), ("later", "later net"), ("later_gross", "later gross")):
    g = (U[a].to_numpy() - T[b].to_numpy()); print(f"{a:12s} largest gap {np.nanmax(abs(g)):.4f}, over 0.01: {(abs(g) > .01).sum()}, one-sided nan {(np.isnan(U[a].to_numpy()) != np.isnan(T[b].to_numpy())).sum()}", {h: int(((abs(g) > .01) & (U.who == h)).sum()) for h in ("drawn", "recorded")})
w = U.w.to_numpy(); y = U.later.to_numpy(); f = np.unique(U.family, return_inverse=True)[1]; ef = lambda x, y, w, n=1000: np.nanstd([rho(x, y, w * np.bincount(rng.integers(0, f.max() + 1, f.max() + 1), minlength=f.max() + 1)[f]) for _ in range(n)])
print("their own t on my later Sharpe", rho(T.own.to_numpy(), y, w), "±", ef(T.own.to_numpy(), y, w), "| mine, days pooled", rho(U.own.to_numpy(), y, w), "±", ef(U.own.to_numpy(), y, w))
q = [];
for _ in range(20): i = rng.integers(0, 2000, 500); q.append(max(np.std([rho(U.past.to_numpy(), K.YM[j], w) for j in i]), 0))
print("past Sharpe: error by months from 500 draws, low/high of 20 tries", min(q), max(q), "-> link in errors", rho(U.past.to_numpy(), y, w) / max(q), rho(U.past.to_numpy(), y, w) / min(q))
U["root"] = [re.search(r"^\d+-\d+\.", k.split("__", 1)[1]) is None for k in U.k]; U["root"] &= [".g" not in k.split("__", 1)[1] and ".b" not in k.split("__", 1)[1] and ".d" not in k.split("__", 1)[1] and ".e" not in k.split("__", 1)[1] for k in U.k]
for lab, z in (("first ideas", U.root), ("descendants", ~U.root)):
    z = z.to_numpy(); print(lab, "books", z.sum(), "drawn", (z & (U.who == "drawn")).sum(), {m: f"{rho(U[m].to_numpy(), y, w * z):+.2f} ± {ef(U[m].to_numpy(), y, w * z, 500):.2f}" for m in ("A", "B", "past")}, "market out", f"{rho(U.past.to_numpy(), U.later_alpha.to_numpy(), w * z):+.2f} ± {ef(U.past.to_numpy(), U.later_alpha.to_numpy(), w * z, 500):.2f}")

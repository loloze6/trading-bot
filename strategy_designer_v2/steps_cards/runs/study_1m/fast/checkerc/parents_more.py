"""After the first print of parents_links.py: the verdict as the channel, 2026 against 2022-2025, what the sizes can see.   VENV_PYTHON -W ignore parents_more.py"""
import io, contextlib, numpy as np, pandas as pd, csv
with contextlib.redirect_stdout(io.StringIO()): import parents_links as K
Q, X, YM, at, Y = K.Q, K.X, K.YM, K.at, K.Y; r = np.random.default_rng(5); f, inv = np.unique(Q.root, return_inverse=True); G = [np.flatnonzero(inv == i) for i in range(len(f))]; KK = [np.concatenate([G[j] for j in r.integers(0, len(G), len(G))]) for _ in range(3000)]; ic = [at[i] for i in Q.id]; c, p = Q.c.to_numpy(), Q.p.to_numpy(); s = Q.parent_status.eq("confirmed").to_numpy()
g = lambda v, m: v[m].mean() - v[~m].mean(); print("children of confirmed parents less the others: %.2f, roots %.2f, months %.2f | the parents themselves: %.2f, roots %.2f" % (g(c, s), np.std([g(c[k], s[k]) for k in KK]), np.std([g(YM[i, ic], s) for i in range(3000)]), g(p, s), np.std([g(p[k], s[k]) for k in KK])))
def level(ids, a, b):
    Z = pd.DataFrame({i: X_[i].loc[a:b] for i in ids}); n = Z.shape[0]; v = (Z.mean() / Z.std() * Y).to_numpy(); m = Z.index.to_period("M"); u = m.unique(); N, S, S2 = [np.array([h(Z.to_numpy()[m == i]) for i in u]) for h in (lambda q: np.isfinite(q).sum(0), lambda q: np.nansum(q, 0), lambda q: np.nansum(q * q, 0))]; W = np.array([np.bincount(r.integers(0, len(u), len(u)), minlength=len(u)) for _ in range(2000)]); A, B, C = W @ N, W @ S, W @ S2; t = np.nanmean((B / A) / np.sqrt(C / A - (B / A) ** 2) * Y, 1); return f"{np.nanmean(v):+.2f} (months {t.std():.2f})"
X_ = {i: X[i]["after"] for i in Q.id}; br = {}
from second_origin import origin
R = pd.read_csv("second_check.csv"); R = R[R.kind == "brief"]
for k in R.itertuples(): br[k.key] = pd.read_csv(f"/root/chk/d2/made{'2' if k.draw == 2 else ''}/{k.n:03d}.after.csv.gz", index_col=0, parse_dates=[0]).A
for nm, ids, src in (("grown children", list(dict.fromkeys(Q.id)), X_), ("from a brief", list(br), br)):
    X_ = src; print(nm, len(ids), {f"{a}-{b}": level(ids, a, b) for a, b in (("2022", "2022"), ("2023", "2023"), ("2024", "2024"), ("2025", "2025"), ("2026", "2026"), ("2022", "2025"))})
sl = K.F(c, p); e = max(.126, .094); print("slope seen from", round(2 * e, 2), "(2 errors),", round(2.6 * e, 2), "(2.6); gap seen from", round(2 * .14, 2), round(2.6 * .14, 2), "| the parents' own spread", p.std().round(2), "| ceiling share through the parent, value + 2 errors (both):", round((sl[7] + 2 * .068) / sl[0], 2))
# if the luck of the parent were the whole of the child's level, what would the gap be? the slope would have to be level / mean of parents
print("slope needed for the parent to carry the whole level:", round(c.mean() / p.mean(), 2), "seen", round(sl[6], 2), "error .13 to .15")

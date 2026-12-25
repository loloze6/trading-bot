"""Second draw, own code, stage 2: the link, its errors, the attacks, the level.   VENV_PYTHON second_links.py   -> second_links.csv, second_level.csv"""
import pathlib, numpy as np, pandas as pd
from scipy.stats import rankdata, pearsonr
R, L, G, gap = pd.read_pickle("/root/chk/read2.pkl"); rng = np.random.default_rng(20261228); N = 2000; H = pathlib.Path(__file__).parent; out = []; R["prog"] = pd.to_numeric(R.prog_t, errors="coerce")
def rho(x, y, Z=None, rank=True):
    k = np.isfinite(x) & np.isfinite(y)
    if k.sum() < 10: return np.nan
    f = rankdata if rank else np.asarray; a, c = f(x[k]), f(y[k])
    if Z: M = np.column_stack([np.ones(k.sum())] + [f(z[k]) for z in Z]); a, c = [v - M @ np.linalg.lstsq(M, v, rcond=None)[0] for v in (a, c)]
    return float(np.corrcoef(a, c)[0, 1])
def months(X):
    m = X.index.to_period("M"); u = m.unique(); V = X.to_numpy(); n, s, q = [np.array([f(V[m == i]) for i in u]) for f in (lambda v: np.isfinite(v).sum(0), lambda v: np.nansum(v, 0), lambda v: np.nansum(v ** 2, 0))]; W = np.array([np.bincount(rng.integers(0, len(u), len(u)), minlength=len(u)) for _ in range(N)]); a, b, c = W @ n, W @ s, W @ q; return (b / a) / np.sqrt(c / a - (b / a) ** 2) * 365 ** .5
def link(d, x, y="later", X=L, Z=None, name="", rank=True):
    a, c = d[x].to_numpy(float), d[y].to_numpy(float); z = [d[q].to_numpy(float) for q in Z] if Z else []; fam, inv = np.unique(d.family, return_inverse=True); g = [np.flatnonzero(inv == i) for i in range(len(fam))]; F, T, J = [], [], []; YM = months(X[d.key]) if y in ("later", "later_alpha") else None
    for i in range(N):
        k = np.concatenate([g[j] for j in rng.integers(0, len(g), len(g))]); zk = [q[k] for q in z]; F.append(rho(a[k], c[k], zk, rank))
        if YM is not None: T.append(rho(a, YM[i], z, rank)); J.append(rho(a[k], YM[i][k], zk, rank))
    s = lambda v: float(np.nanstd(v)) if v else np.nan; r = rho(a, c, z, rank); e = np.nanmax([s(F), s(T)]); out.append(dict(what=name, measure=x, against=y, books=int((np.isfinite(a) & np.isfinite(c)).sum()), families=len(fam), link=r, err_fam=s(F), err_months=s(T), err_both=s(J), in_errors=r / e)); return r, e
S = R[(R.draw == 2) & R.usable].reset_index(drop=True); r, e = link(S, "A", name="THE QUESTION")
link(S, "A", Z=["past_cost", "past_long"], name="cost and long out"); link(S, "A", Z=["past_cost", "past_net_long"], name="cost and net long out")
for m in ("past", "own", "prog", "B", "avg", "slp", "past_cost", "past_long", "past_net_long"): link(S, m, name="information")
link(S, "A", rank=False, name="Pearson"); link(S, "A", "later_gross", name="before costs"); link(S, "A", "later_alpha", G, name="market out"); link(S, "past", "later_alpha", G, name="market out")
for y in range(2022, 2027): link(S, "A", f"y{y}", name="by year")
for b in ("1d",): link(S[S.bar == b].reset_index(drop=True), "A", name="daily only")
F1 = R[(R.draw == 1) & R.usable & (R.kind == "brief")].reset_index(drop=True); link(F1, "A", name="first draw's from a brief (post hoc, not evidence)")
for k in ("pattern", "child"): link(R[(R.draw == 1) & R.usable & (R.kind == k)].reset_index(drop=True), "A", name="first draw " + k)
O = pd.DataFrame(out); O.to_csv(H / "second_links.csv", index=False, float_format="%.4f"); pd.set_option("display.width", 200); print(O.round(3).to_string())
x, y = S.A.to_numpy(), S.later.to_numpy(); j = [(rho(np.delete(x, i), np.delete(y, i)), S.n[i]) for i in range(len(S))]; print("one book left out: from", min(j), "to", max(j)); print("families", S.family.nunique(), "| bars", S.bar.value_counts().to_dict(), "| A missing", int(S.A.isna().sum()))
cc = L[S.key].corr(min_periods=250).to_numpy(); print("pairs of later days above 0.95:", int((np.triu(cc, 1) > .95).sum()), "above 0.8:", int((np.triu(cc, 1) > .8).sum()))
pr = lambda n: (rho(np.arange(9.), np.arange(9.)), n)
print("value + 2 errors", r + 2 * e, "| power at 2.6 errors: true link -> share seen", {t: round(float((rng.normal(t, e, 100000) / e >= 2.6).mean()), 2) for t in (.1, .2, .3, .4, .5)})
# no skill
M = (L - G)[S.key]; E = G[S.key] - G[S.key].mean(); mo = E.index.to_period("M"); u = mo.unique(); V = E.to_numpy(); ee = np.array([np.nansum(V[mo == q], 0) for q in u]); nn = np.array([np.isfinite(V[mo == q]).sum(0) for q in u]); q = []
for _ in range(5000): k = np.bincount(rng.integers(0, len(u), len(u)), minlength=len(u)); q.append(rho(x, ((M.mean().to_numpy() + (k @ ee) / (k @ nn)) / L[S.key].std().to_numpy())))
q = np.array(q); print("no skill: middle %.2f spread %.2f, 1 in 40 above %.2f, at or above the real %.4f" % (np.median(q), q.std(), np.quantile(q, .975), (q >= r).mean()))
t = S.A.rank(pct=True); print("later net Sharpe by third of A:", [round(S.later[(t > a) & (t <= a + 1/3 + 1e-9)].mean(), 2) for a in (0, 1/3, 2/3)], "| mean later net / gross", S.later.mean().round(2), S.later_gross.mean().round(2), "above 0:", int((S.later > 0).sum()))
# level
def mean(d, c):
    v = d[c].to_numpy(float); fam, inv = np.unique(d.family, return_inverse=True); k = np.isfinite(v); s = np.bincount(inv[k], v[k], len(fam)); n = np.bincount(inv[k], minlength=len(fam)); w = np.array([np.bincount(rng.integers(0, len(fam), len(fam)), minlength=len(fam)) for _ in range(N)]); return v[k].mean(), np.nanstd((w @ s) / (w @ n)), int(k.sum())
Q = []; R["change"] = R.A_after_year - R.A_year
for lab, W in (("all with the figure", R), ("usable", R[R.usable])):
    for g, d in [("brief, both draws", W[W.kind == "brief"]), ("brief, draw 1", W[(W.kind == "brief") & (W.draw == 1)]), ("brief, draw 2", W[(W.kind == "brief") & (W.draw == 2)]), ("pattern", W[W.kind == "pattern"]), ("child", W[W.kind == "child"])]:
        z = {"books": lab, "kind": g, "n": len(d)}
        for c in ("A", "A_after", "A_year", "A_after_year", "change", "B", "B_after", "later"): m = mean(d, c); z[c] = f"{m[0]:+.2f} ± {m[1]:.2f} ({m[2]})"
        Q.append(z)
Q = pd.DataFrame(Q); Q.to_csv(H / "second_level.csv", index=False); print(Q.to_string())
B2 = R[R.kind == "brief"]; print("same shared months? spread of the mean level after, months drawn again is in second_attack")

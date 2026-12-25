"""PARENTS_PLAN.md, stage 2.   VENV_PYTHON parents_links.py   -> parents_pairs.csv, printed tables"""
import pathlib, numpy as np, pandas as pd
from scipy.stats import rankdata
g, X, where = pd.read_pickle("/root/chk/parents.pkl"); rng = np.random.default_rng(20261229); N = 3000; Y = 365 ** .5; ok = lambda s: s is not None and len(s) > 250 and s.std() > 0 and (s != 0).sum() >= 30
yr = lambda s: float(s.mean() / s.std() * Y) if ok(s) else np.nan
P = g.assign(c_to=[yr(X[i]["to"]) for i in g.id], c=[yr(X[i]["after"]) for i in g.id], p_to=[yr(X[i]["to"]) if i in X else np.nan for i in g.parent], p=[yr(X[i]["after"]) if i in X else np.nan for i in g.parent], src=[where[i].split()[0] for i in g.parent])
def out_of(a, b, w=None):
    """child's days, parent's days taken out: weight on (a, b)'s own days, or given"""
    j = pd.concat([a, b], axis=1, keys="ab").fillna(0); b_ = j.a.cov(j.b) / j.b.var() if w is None else w; r = j.a - b_ * j.b; return r.mean() / j.a.std() * Y, b_, j.a.corr(j.b), r
A = [];
for r in P.itertuples():
    if not (np.isfinite(r.c) and np.isfinite(r.p)): A.append((np.nan,) * 4); continue
    e, w, c, _ = out_of(X[r.id]["after"], X[r.parent]["after"]); wt = out_of(X[r.id]["to"], X[r.parent]["to"])[1] if ok(X[r.id]["to"]) and ok(X[r.parent]["to"]) else np.nan; A.append((e, c, w, out_of(X[r.id]["after"], X[r.parent]["after"], wt)[0] if np.isfinite(wt) else np.nan))
P[["own_left", "corr", "w", "own_left_w21"]] = A; P.to_csv(pathlib.Path(__file__).with_name("parents_pairs.csv"), index=False, float_format="%.4f"); print("children", len(P), "with both", int((P.c.notna() & P.p.notna()).sum()), "roots", P.root.nunique(), P.src.value_counts().to_dict())
Q = P[P.c.notna() & P.p.notna()].reset_index(drop=True); ids = sorted(set(Q.id) | set(Q.parent)); Z = pd.DataFrame({i: X[i]["after"] for i in ids}); mo = Z.index.to_period("M"); u = mo.unique(); V = Z.to_numpy(); n, s, q = [np.array([f(V[mo == i]) for i in u]) for f in (lambda v: np.isfinite(v).sum(0), lambda v: np.nansum(v, 0), lambda v: np.nansum(v * v, 0))]; W = np.array([np.bincount(rng.integers(0, len(u), len(u)), minlength=len(u)) for _ in range(N)]); a, b, c = W @ n, W @ s, W @ q; YM = (b / a) / np.sqrt(c / a - (b / a) ** 2) * Y; at = {k: j for j, k in enumerate(ids)}
def F(c, p):
    lo = p <= 0; sl = np.polyfit(p, c, 1)[0]; rk = np.corrcoef(rankdata(c), rankdata(p))[0, 1]; return np.array([c.mean(), p.mean(), (p - c).mean(), c[lo].mean() if lo.any() else np.nan, c[~lo].mean(), c[~lo].mean() - c[lo].mean() if lo.any() else np.nan, sl, sl * p.mean(), c.mean() - sl * p.mean(), sl * p.mean() / c.mean(), rk])
NM = ["children after", "parents after", "parents less children", "children, parent <= 0", "children, parent > 0", "gap of the two", "slope child on parent", "at most through the parent", "child at a parent of 0", "share at most", "rank link"]
def read(Q, name):
    c, p = Q.c.to_numpy(), Q.p.to_numpy(); f, inv = np.unique(Q.root, return_inverse=True); G = [np.flatnonzero(inv == i) for i in range(len(f))]; ic, ip = [at[i] for i in Q.id], [at[i] for i in Q.parent]; R = F(c, p); K = [np.concatenate([G[j] for j in rng.integers(0, len(G), len(G))]) for _ in range(N)]; E = [np.nanstd([F(c[k], p[k]) for k in K], 0), np.nanstd([F(YM[i, ic], YM[i, ip]) for i in range(N)], 0), np.nanstd([F(YM[i, ic][k], YM[i, ip][k]) for i, k in enumerate(K)], 0)]; L = np.nanpercentile([F(c[k], p[k]) for k in K], [2.5, 97.5], axis=0)
    t = pd.DataFrame({"what": NM, "value": R, "err roots": E[0], "err months": E[1], "err both": E[2], "low": L[0], "high": L[1]}); print(f"\n== {name}: {len(Q)} pairs, {len(f)} roots, {Q.parent.nunique()} parents, {int((p <= 0).sum())} parents at or under 0\n", t.round(3).to_string(index=False)); return t
if __name__ == "__main__":
    read(Q, "all"); read(Q[Q.how == "child"].reset_index(drop=True), "children only"); read(Q[~Q.src.eq("own")].reset_index(drop=True), "parents not read from an own-coins record in git"); read(Q[Q.depth == 1].reset_index(drop=True), "parent is the first idea"); one = Q.groupby("parent").first().reset_index(); read(one, "one child a parent")
    print("\nleft one root out, slope:", *[round(f([np.polyfit(Q.p[Q.root != r], Q.c[Q.root != r], 1)[0] for r in Q.root.unique()]), 3) for f in (min, max)])
    m = lambda v, k: f"{np.nanmean(v):+.2f}"; print("child's days with the parent's taken out: level", Q.own_left.mean().round(3), "| weight fitted to 2021:", Q.own_left_w21.mean().round(3), "on", int(Q.own_left_w21.notna().sum()), "(children there", Q.c[Q.own_left_w21.notna()].mean().round(3), ") | link of days, quartiles", Q["corr"].quantile([.1, .25, .5, .75, .9]).round(2).tolist())
    r = np.random.default_rng(1); f, inv = np.unique(Q.root, return_inverse=True); G = [np.flatnonzero(inv == i) for i in range(len(f))]; v = Q.own_left.to_numpy(); v2 = Q.own_left_w21.to_numpy(); K = [np.concatenate([G[j] for j in r.integers(0, len(G), len(G))]) for _ in range(N)]; print("error by roots", np.std([v[k].mean() for k in K]).round(3), np.std([np.nanmean(v2[k]) for k in K]).round(3))
    RS = pd.DataFrame({x.id: out_of(X[x.id]["after"], X[x.parent]["after"])[3] / X[x.id]["after"].std() for x in Q.itertuples()}); mm = RS.index.to_period("M"); uu = mm.unique(); s = np.array([np.nansum(RS.to_numpy()[mm == i], 0) for i in uu]); n = np.array([np.isfinite(RS.to_numpy()[mm == i]).sum(0) for i in uu]); print("error by months", np.std([((w @ s) / (w @ n) * Y).mean() for w in W[:, :len(uu)]]).round(3) if len(uu) == W.shape[1] else "months differ")
    print("\nby the parent's verdict on all years"); print(Q.assign(parent_status=Q.parent_status.fillna("not known")).groupby("parent_status")[["p_to", "p", "c_to", "c"]].agg(["mean", "count"]).round(2).to_string())
    H = Q[Q.p_to.notna() & Q.c_to.notna()]; print("\nfall to 2021 -> after, pairs", len(H), "parents", H.p_to.mean().round(2), H.p.mean().round(2), "children", H.c_to.mean().round(2), H.c.mean().round(2)); 
    q = Q.p.rank(pct=True); print("children by third of their parent:", [(round(Q.p[(q > a) & (q <= a + 1/3 + 1e-9)].mean(), 2), round(Q.c[(q > a) & (q <= a + 1/3 + 1e-9)].mean(), 2)) for a in (0, 1/3, 2/3)])
    x = np.column_stack([np.ones(len(H)), H.p, H.p_to]); print("child on parent after AND parent to 2021:", np.linalg.lstsq(x, H.c, rcond=None)[0].round(2)); x = np.column_stack([np.ones(len(H)), H.p, H.c_to]); print("child on parent after AND child to 2021:", np.linalg.lstsq(x, H.c, rcond=None)[0].round(2))

    # the days no parent's verdict saw: 2026
    s6 = lambda x: float(x.mean() / x.std() * Y) if len(x) > 100 and x.std() > 0 else np.nan
    C5, C6 = [np.array([s6(X[i]["after"].loc[a:b]) for i in Q.id]) for a, b in (("2022", "2025"), ("2026", "2026"))]; p = Q.p.to_numpy()
    for nm, v in (("2022-2025, seen by the parent's verdict", C5), ("2026 to Aug, not seen", C6)):
        k0 = np.isfinite(v); fn = lambda k: np.array([v[k].mean(), np.polyfit(p[k], v[k], 1)[0], v[k][p[k] > 0].mean() - v[k][p[k] <= 0].mean()]); K2 = [k[k0[k]] for k in K]; print(f"child {nm}: {k0.sum()} children; level, slope on parent, gap", fn(np.flatnonzero(k0)).round(2), "err roots", np.nanstd([fn(k) for k in K2], 0).round(2))

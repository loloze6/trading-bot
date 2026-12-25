"""Stage 3 of LATER_PLAN.md: links, errors, attacks.   VENV_PYTHON later_links.py   -> later_links.csv"""
import pathlib, numpy as np, pandas as pd
R, L, G, P = pd.read_pickle("/root/chk/read.pkl"); rng = np.random.default_rng(20261226); B = 2000
b = np.array([q[1:] for q in P["bets"]], float); print("bets: largest gap", np.nanmax(b, 0), "nan", np.isnan(b).sum(0))
def wr(x, w): o = np.argsort(x, kind="stable"); xs = x[o]; c = np.cumsum(w[o]); _, i, inv = np.unique(xs, return_index=True, return_inverse=True); e = np.append(c[i[1:] - 1], c[-1]); s = np.append(0, e[:-1]); r = np.empty(len(x)); r[o] = ((s + e) / 2)[inv]; return r
def rho(x, y, w, Z=None):
    k = np.isfinite(x) & np.isfinite(y) & (w > 0); x, y, w = x[k], y[k], w[k]
    if len(x) < 10: return np.nan
    a, c = wr(x, w), wr(y, w)
    if Z is not None: M = np.column_stack([np.ones(len(x))] + [wr(z[k], w) for z in Z]); q = np.sqrt(w)[:, None]; a, c = [v - M @ np.linalg.lstsq(M * q, v * q[:, 0], rcond=None)[0] for v in (a, c)]
    a, c = a - np.average(a, weights=w), c - np.average(c, weights=w); return float((w * a * c).sum() / np.sqrt((w * a * a).sum() * (w * c * c).sum()))
def months(L):
    """later Sharpe of every book under B draws of the 56 months (same months for all books)"""
    m = L.index.to_period("M"); u = m.unique(); X = L.to_numpy(); n = np.array([np.isfinite(X[m == q]).sum(0) for q in u]); s = np.array([np.nansum(X[m == q], 0) for q in u]); q2 = np.array([np.nansum(X[m == q] ** 2, 0) for q in u]); W = np.array([np.bincount(rng.integers(0, len(u), len(u)), minlength=len(u)) for _ in range(B)])
    N, S1, S2 = W @ n, W @ s, W @ q2; return (S1 / N) / np.sqrt(S2 / N - (S1 / N) ** 2) * 365 ** .5
U = R[R.usable].reset_index(drop=True); YM = months(L[U.key]); GM = months(G[U.key]); out = []
def link(x, y="later", d=U, w=None, Z=None, M=None, name=""):
    ix = d.index.to_numpy(); X, Y = d[x].to_numpy(float), d[y].to_numpy(float); w = d.w.to_numpy(float) if w is None else w; z = [d[c].to_numpy(float) for c in Z] if Z else None; M = YM if M is None else M; r = rho(X, Y, w, z); f = d.family.to_numpy(); uf, inv = np.unique(f, return_inverse=True); F, T, J = [], [], []
    for i in range(B if not Z else 500):
        k = np.bincount(rng.integers(0, len(uf), len(uf)), minlength=len(uf))[inv]; F.append(rho(X, Y, w * k, z))
        if y in ("later", "later_alpha"): T.append(rho(X, M[i, ix], w, z)); J.append(rho(X, M[i, ix], w * k, z))
    s = lambda v: float(np.nanstd(v)) if v else np.nan; o = dict(what=name, measure=x, against=y, books=int((np.isfinite(X) & np.isfinite(Y)).sum()), families=len(uf), link=r, err_fam=s(F), err_months=s(T), err_both=s(J), months_mean=float(np.nanmean(T)) if T else np.nan); o["in_errors"] = r / np.nanmax([o["err_fam"], o["err_months"]]); out.append(o)
ALL = ("A", "B", "avg", "slp", "own", "past"); D, C = U[U.who == "drawn"], U[U.who == "recorded"]
for m in ALL + ("past_gross", "past_alpha", "past_cost", "past_long", "past_net_long"): link(m, name="every book")
for m in ALL: link(m, d=D, w=np.ones(len(D)), name="drawn alone"); link(m, d=C, name="recorded alone")
U["prog"] = pd.to_numeric(U.prog_t, errors="coerce").where(U.who == "drawn", U.own); link("prog", name="program's t for drawn"); D = U[U.who == "drawn"]; link("prog", d=D, w=np.ones(len(D)), name="drawn alone")
link("past_gross", "later_gross", name="before costs, both sides")
for q in (["past_cost"], ["past_long"], ["past_cost", "past_long"], ["past_cost", "past_net_long"], ["past_cost", "past_pos"]): link("past", Z=q, name="ranks taken out: " + "+".join(q))
for m in ALL + ("past_alpha",): link(m, "later_alpha", M=GM, name="market taken out of later days")
for y in range(2022, 2027): link("past", f"y{y}", name="by year")
for y in (2022, 2023, 2024): link(f"past{y}", f"after{y}", name="other dates")
# twins by later days
cc = L[U.key].corr(min_periods=250).to_numpy(); keep, w = [], U.w.to_numpy(float).copy()
for i in np.argsort(-w, kind="stable"):
    h = [j for j in keep if cc[i, j] > .95]
    if h: w[i] = 0
    else: keep.append(i)
print("one book under several names, correlation above 0.95: dropped", (w == 0).sum(), "of which drawn", ((w == 0) & (U.who == "drawn")).sum())
T = U.loc[sorted(keep)]
for m in ALL: link(m, d=T, w=w[T.index], name="counted once")
O = pd.DataFrame(out); O.to_csv(pathlib.Path(__file__).with_name("later_links.csv"), index=False, float_format="%.4f"); pd.set_option("display.width", 220); print(O.round(3).to_string())
# confirmed then
c = (D.early == "confirmed").to_numpy(); print("early", D.early.value_counts(dropna=False).to_dict(), "all 100", R[R.who == "drawn"].early.value_counts(dropna=False).to_dict()); y = D.later.to_numpy(); ix = D.index.to_numpy(); uf, inv = np.unique(D.family, return_inverse=True); g = lambda v, k: np.average(v[c], weights=k[c]) - np.average(v[~c], weights=k[~c]) if k[c].sum() and k[~c].sum() else np.nan; one = np.ones(len(D))
print("confirmed less others, later net Sharpe: means", y[c].mean(), y[~c].mean(), "middles", np.median(y[c]), np.median(y[~c]), "gap", g(y, one), "err fam", np.nanstd([g(y, np.bincount(rng.integers(0, len(uf), len(uf)), minlength=len(uf))[inv].astype(float)) for _ in range(B)]), "months", np.std([g(YM[i, ix], one) for i in range(B)]), "alpha gap", g(D.later_alpha.to_numpy(), one))
print("weight: share of drawn", D.w.sum() / U.w.sum(), "equivalent number of books", U.w.sum() ** 2 / (U.w ** 2).sum(), "| later net Sharpe mean drawn/recorded", D.later.mean(), C.later.mean(), "| later corr with market, middle", U.groupby("who").later_mkt.median().to_dict(), "| kinds", D.kind.value_counts().to_dict(), "| families", D.family.nunique(), "| idle", D.idle.median())

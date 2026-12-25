"""Finding 82: "on whole records today's rules do not choose v28". The choice (combine, step 10: common/distinct_bets.md) made again by my own code from the days themselves.
  PRICE_SERIES=spot CACHE=DIR WHOLE=DIR_of_fast_whole WHO=whole_b_who.csv VENV_PYTHON -W ignore choice_again.py read | choose | near | shake    -> CACHE/choice/, choice_again.json
RECORDS. committed: chart_bars of the 283 candidates' common records. whole: the 215 records made again in full by other machines (fast/whole/days), the others as committed: NOT the size session's filled ones.
THE RULE, unchanged. Box = a regime (at the day's close; the shared regime.bar_states, a definition) and a side; a strategy is placed in a box holding 10 % of its days in a position. Admitted: paying, or failed on the Calmar alone; confirmed by step 5 on its common record; in no box of its own a next-day return with t at or under -2. Same bet: a shared box, 365 days or more in common on the days of the shared regimes, correlation in size at or above 0.6. Chosen: the most strategies, no two the same bet; then the least sum of the correlations of the pairs compared. Weights: equal risk.
Mine: the reading, the boxes, t, correlations, the two integer programs (written another way: one constraint a clique, not a pair), the weights (rebuild_traded.equal_risk).
Known differences, said: in a remade record the position of a window's last close is not kept (it earns nothing there), so it is not counted in the 10 %; step 5's answers are the committed ones, then, beside, those of the remade records.
Written before any whole choice of mine:
 (1) PASS if the committed records give v28's 36 exactly.   (2) CONFIRMED if the whole ones do not give v28 and my set shares 28 or more of the author's 33.
 (4) A NEAR TIE if a set of the largest size holding 90 % or more of the v28 members still admitted costs under 2 % more on the tie-break sum, OR if dropping one window of 32 from the records changes as many members as the whole records did (12 out). Else A CLEAR GAP.
Why this can't leak: finished records to 2026-08-31, on the dates v28 was chosen on; the choice reads no gain but the t of rule 2; nothing is proposed."""
import json, os, sys, warnings; warnings.filterwarnings("ignore"); from concurrent.futures import ProcessPoolExecutor; from pathlib import Path
import numpy as np, pandas as pd
import whole_own as O; SC, W, ROWS, nm = O.SC, O.W, O.ROWS, O.nm; C = O.C / "choice82"; C.mkdir(exist_ok=True); WH = Path(os.environ["WHOLE"]); P = json.loads((SC / "orchestration/combine/portfolios/v28/portfolio.json").read_text()); CAND = P["candidates"]; V28 = {b["key"]: b["weight"] for b in P["books"]}
sys.path.insert(0, str(SC / "common")); import regime as R
REG = list(R.REGIMES); CO = O.COINS; DAYS = pd.date_range("2016-01-01", "2026-08-31"); WIN = pd.Series({q: i + 1 for i, y in enumerate(W) for q in pd.date_range(y["test"]["start"], y["test"]["end"])}).reindex(DAYS).fillna(0).astype(int).to_numpy()
def remade():
    """{key: file} of the records made again in full"""
    M = {}; md = {nm(k): k for k in ROWS}
    for d in sorted((WH / "days").iterdir()):
        num = pd.read_csv(WH / f"{d.name}.csv").set_index("n").key.to_dict() if "n" in pd.read_csv(WH / f"{d.name}.csv", nrows=1) else {}
        for f in d.glob("*.csv.gz"):
            s = f.name[:-7]; k = md.get(s) or (num.get(int(s)) if s.isdigit() else None) or (s if s in ROWS else None)
            if k is None: q = [x for x in ROWS if x.startswith(s)]; q = [x for x in q if x in set(pd.read_csv(WH / f"{d.name}.csv").key)] if len(q) > 1 else q; assert len(q) == 1, (d.name, s, len(q)); k = q[0]
            if k in M: x, y = [pd.read_csv(z).assign(coin=lambda t: t.coin.str.removesuffix("USD"), day=lambda t: t.day.astype(str).str[:10]).set_index(["day", "coin"]).sort_index() for z in (M[k], f)]; print("made twice:", nm(k), len(x), len(y), "days; largest gap", float((x[["ret", "prev_pos", "turn"]] - y[["ret", "prev_pos", "turn"]]).abs().max().max())); assert x.index.equals(y.index)
            M[k] = f
    return M
def step5_now():
    o = {}
    for f in WH.glob("*.csv"):
        x = pd.read_csv(f)
        if {"key", "step5 now", "step5 then"} <= set(x): o.update({k: (a, b) for k, a, b in zip(x.key, x["step5 then"], x["step5 now"])})
    return o
_r = {}
def regimes(coin, bar):
    """the regime at each day's last bar: 0 to 5, -1 unknown"""
    if (coin, bar) not in _r:
        s = R.bar_states(coin + "USD", bar); t = s[R.COLUMNS["trend"]].astype(str) + " " + s[R.COLUMNS["agitation"]].astype(str); d = t.groupby(pd.DatetimeIndex(s.index).normalize()).last(); _r[coin, bar] = d.map({x: i for i, x in enumerate(REG)}).fillna(-1).astype(int).reindex(DAYS, fill_value=-1).to_numpy()
    return _r[coin, bar]
def read(a):
    """a book as arrays day x coin: return of the day, position at the close before it, that close's day (row), and at a window's last close the position"""
    k, f = a; T = pd.Series(range(len(DAYS)), DAYS); ret = np.full((len(DAYS), 25), np.nan); pp = np.full_like(ret, np.nan); fr = np.full(ret.shape, -1); end = np.full_like(ret, np.nan); ci = {c: i for i, c in enumerate(CO)}
    if f is None:
        b = pd.read_csv(O.REC(k) / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "position", "value"]); b["day"] = pd.to_datetime(b.timestamp.str[:10]); d = b.sort_values(["coin", "window", "timestamp"]).groupby(["coin", "window", "day"], as_index=False).last(); d["position"] = d.position.fillna(0.); g = d.groupby(["coin", "window"]); d["ret"] = g.value.pct_change(); d["pp"] = g.position.shift(1); d["from"] = g.day.shift(1); l = g.tail(1); end[T[l.day].to_numpy(), l.coin.str[:-3].map(ci)] = l.position; d = d.dropna(subset=["ret"]).drop_duplicates(["day", "coin"]); d["coin"] = d.coin.str[:-3]
    else:
        d = pd.read_csv(f).rename(columns={"prev_pos": "pp"}); d["coin"] = d.coin.str.removesuffix("USD"); d["day"] = pd.to_datetime(d.day.astype(str).str[:10]); d = d.sort_values(["coin", "day"]); w = WIN[T[d.day].to_numpy()]; q = d.groupby(["coin", w]).day.shift(1); d["from"] = q.fillna(d.day - pd.Timedelta("1D")); assert not d.duplicated(["day", "coin"]).any()
    i, j = T[d.day].to_numpy(), d.coin.map(ci).to_numpy(); ret[i, j] = d.ret; pp[i, j] = d.pp.fillna(0); fr[i, j] = T.reindex(d["from"]).fillna(-1).to_numpy(); rg = np.stack([regimes(c, ROWS[k]["bar"]) for c in CO], 1); return k, ret, pp, fr, end, rg
def small(a):
    k, ret, pp, fr, end, rg = read(a); wn = WIN; now = np.where(np.isfinite(ret), rg, -1); S = np.stack([np.where(now == r, ret, 0).sum(1) for r in range(6)], 1); N = np.stack([(now == r).sum(1) for r in range(6)], 1)
    i, j = np.nonzero(np.isfinite(ret)); f = fr[i, j]; g = np.where(f >= 0, rg[f, j], -1); p = pp[i, j]; h = (np.abs(p) > 1e-9) & (g >= 0); ei, ej = np.nonzero(np.isfinite(end) & (np.abs(np.nan_to_num(end)) > 1e-9)); eg = rg[ei, ej]; m = eg >= 0
    held = pd.DataFrame({"w": wn[i[h]], "g": g[h], "s": np.sign(p[h]), "x": ret[i, j][h]}); last = pd.DataFrame({"w": wn[ei[m]], "g": eg[m], "s": np.sign(end[ei, ej][m]), "x": np.nan}); c = pd.concat([held, last]).groupby(["w", "g", "s"]).x.agg(n="size", k="count", a="sum", b=lambda v: (v ** 2).sum()).reset_index()
    return k, S.astype(np.float32), N.astype(np.int8), c, np.where(np.isfinite(ret).any(1), np.nan_to_num(ret).sum(1) / np.maximum(np.isfinite(ret).sum(1), 1), np.nan)
def load(kind):
    f = C / f"{kind}.pkl"
    if f.exists(): return pd.read_pickle(f)
    M = remade() if kind == "whole" else {}
    with ProcessPoolExecutor(4) as ex: X = {r[0]: r[1:] for r in ex.map(small, [(k, M.get(k)) for k in CAND], chunksize=4)}
    pd.to_pickle(X, f); return X
def calmar_only(k):
    f = SC / "06_profitability" / ROWS[k]["run"] / "checks" / ROWS[k]["id"] / "result.json"; return ROWS[k]["kind"] == "confirmed" and f.exists() and [m["measure"] for m in json.loads(f.read_text())["measures"] if not m["passed"]] == ["calmar_min"]
def step5(k): f = SC / "orchestration/common_record" / ROWS[k]["run"] / f"{ROWS[k]['id']}.json"; return (json.loads(f.read_text()).get("step5") or {}).get("status") if f.exists() else None
def admit(X, five=None, out=()):
    B, why, T = {}, {}, {}
    for k in CAND:
        c = X[k][2]; c = c[~c.w.isin(out)].groupby(["g", "s"])[["n", "k", "a", "b"]].sum(); tot = c.n.sum(); c["share"] = c.n / tot; m = c.a / c.k; sd = ((c.b - c.k * m ** 2) / (c.k - 1)) ** .5; c["t"] = m / sd * c.k ** .5; box = c[c.share >= .1]; T[k] = {(REG[int(g)], "long" if s > 0 else "short"): round(float(t), 2) for (g, s), t in box.t.items()}; q = (five or {}).get(k) or step5(k)
        if not (ROWS[k]["kind"] == "paying" or calmar_only(k)): why[k] = "step 6"
        elif box.empty: why[k] = "no box"
        elif q != "confirmed": why[k] = f"step 5: {q}"
        elif (box.t <= -2).any(): why[k] = f"loses {[(b, t) for b, t in T[k].items() if t <= -2]}"
        else: B[k] = [(int(g), int(s)) for g, s in box.index]
    return B, why, T
def pairs(X, B, out=()):
    K = sorted(B, key=lambda k: (ROWS[k].get("made_utc", ""), k)); n = len(K); Cm = np.zeros((n, n)); cmp = np.zeros((n, n), bool); ok = ~np.isin(WIN, list(out)); memo = {}
    def ser(i, rs):
        if (i, rs) not in memo: S, N = X[K[i]][0][:, list(rs)].sum(1), X[K[i]][1][:, list(rs)].astype(int).sum(1); memo[i, rs] = np.where((N > 0) & ok, S / np.maximum(N, 1), np.nan)
        return memo[i, rs]
    for i in range(n):
        for j in range(i + 1, n):
            sb = set(B[K[i]]) & set(B[K[j]])
            if not sb: continue
            rs = tuple(sorted({g for g, _ in sb})); a, b = ser(i, rs), ser(j, rs); m = np.isfinite(a) & np.isfinite(b)
            if m.sum() >= 365:
                c = abs(np.corrcoef(a[m].astype(float), b[m].astype(float))[0, 1])
                if c == c: Cm[i, j] = Cm[j, i] = c; cmp[i, j] = cmp[j, i] = True
    return K, Cm, cmp
def cliques(E):
    """edges covered by cliques: a stronger form than one line a pair"""
    n = len(E); left = {(i, j) for i in range(n) for j in range(i + 1, n) if E[i, j]}; Q = []
    while left:
        i, j = min(left); q = [i, j]
        for v in sorted(range(n), key=lambda v: -E[v].sum()):
            if v not in q and all(E[v, u] for u in q): q.append(v)
        Q.append(q); left -= {(min(a, b), max(a, b)) for a in q for b in q if a != b}
    return Q
def solve(K, Cm, cmp, size=None, want=None, least=None, limit=900):
    """the largest set; then the least sum. want: keys to hold as many of as can be (at that size), then the least sum at that number (or at `least`)."""
    from scipy.optimize import milp, LinearConstraint as L, Bounds; from scipy.sparse import lil_matrix
    n = len(K); E = cmp & (Cm >= .6 - 1e-12); Q = cliques(E); A = lil_matrix((len(Q), n))
    for r, q in enumerate(Q): A[r, q] = 1
    A = A.tocsr(); st = []
    if size is None: r = milp(-np.ones(n), constraints=L(A, -np.inf, 1), integrality=np.ones(n), bounds=Bounds(0, 1), options={"time_limit": limit}); size = int(round(-r.fun)); st.append(r.status)
    extra = [L(np.ones((1, n)), size, size)]
    if want is not None:
        v = np.array([k in want for k in K], float)
        if least is None: r = milp(-v, constraints=[L(A, -np.inf, 1), *extra], integrality=np.ones(n), bounds=Bounds(0, 1), options={"time_limit": limit}); least = int(round(-r.fun)); st.append(r.status)
        extra.append(L(v[None], least, np.inf))
    pr = [(i, j) for i in range(n) for j in range(i + 1, n) if cmp[i, j] and not E[i, j]]; m = len(pr); Z = lil_matrix((m, n + m))
    for r, (i, j) in enumerate(pr): Z[r, i] = Z[r, j] = 1; Z[r, n + r] = -1
    from scipy.sparse import hstack, csr_matrix
    pad = lambda M: hstack([csr_matrix(M), csr_matrix((M.shape[0], m))]).tocsr()
    r = milp(np.r_[1e-9 * np.argsort(np.argsort(np.array(K, dtype=object))), [Cm[i, j] for i, j in pr]], constraints=[L(pad(A), -np.inf, 1), L(Z.tocsr(), -np.inf, 1), *[L(pad(np.atleast_2d(e.A)), e.lb, e.ub) for e in extra]], integrality=np.r_[np.ones(n), np.zeros(m)], bounds=Bounds(0, 1), options={"time_limit": limit}); st.append(r.status); x = np.round(r.x[:n]).astype(bool); return [K[i] for i in range(n) if x[i]], size, total(K, Cm, cmp, [K[i] for i in range(n) if x[i]]), st, least
def total(K, Cm, cmp, H): i = [K.index(k) for k in H]; return round(float(sum(Cm[a, b] for x, a in enumerate(i) for b in i[x + 1:] if cmp[a, b])), 3)
def weights(X, H): Q = pd.DataFrame({k: X[k][3] for k in H}).fillna(0); Q = Q[np.isin(WIN, range(1, 33))]; return dict(zip(H, O.T.equal_risk(Q.cov().to_numpy())))
def one(a):
    kind, five, out = a; X = load(kind); B, why, T = admit(X, five, out); K, Cm, cmp = pairs(X, B, out); H, size, s, st, _ = solve(K, Cm, cmp); return {"admitted": len(B), "why": why, "t": T, "K": K, "C": Cm, "cmp": cmp, "held": H, "size": size, "sum": s, "status": st}
if __name__ == "__main__":
    w = sys.argv[1]
    if w == "read":
        M = remade(); print("remade", len(M), "of them candidates", len(set(M) & set(CAND)), "in v28", len(set(M) & set(V28))); five = step5_now(); print("step 5 turned, candidates:", {nm(k): v for k, v in five.items() if v[0] != v[1] and k in CAND}); [print(k, len(load(k))) for k in ("committed", "whole")]
    if w == "choose":
        five = {k: b for k, (a, b) in step5_now().items()}
        with ProcessPoolExecutor(3) as ex: r = dict(zip(("committed", "whole", "whole, step 5 of the remade records"), ex.map(one, [("committed", None, ()), ("whole", None, ()), ("whole", five, ())])))
        pd.to_pickle(r, C / "choose.pkl"); [print(k, v["admitted"], "admitted", v["size"], v["sum"], v["status"], "in v28", len(set(v["held"]) & set(V28))) for k, v in r.items()]

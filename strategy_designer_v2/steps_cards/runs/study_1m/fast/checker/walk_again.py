"""Finding 82, second part: the walk. At each of 24 dates (after windows 8 to 31 of 32) today's rules choose from what was known then; the choice runs the next window. By my own code, on the committed and on the whole records (choice_again.py's: 215 remade by other machines).
  same environment as choice_again.py    VENV_PYTHON -W ignore walk_again.py data | walk | tied    -> CACHE/choice82/, walk_again.json
AT A DATE k: the 229 books with a research record made before v28's judgment. Step 6 again on each book's OWN research record cut at the date, on the days of the regime it names: Sharpe above 0, above holding's, above 0 with any window out, an entry in 100 coin-days (its Calmar not asked, as v28's rules). Step 5's answer: the committed one (it is read on the whole record: known, not corrected). Then boxes, evidence, same bets, the largest set, equal-risk weights, on windows 1 to k of the common records. Run on window k+1: a coin's day = the weighted sum, the portfolio's = the mean over the coins with a row of a held strategy.
FIGURES: size for a 20 % worst fall over 2018-26, % a year, Sharpe, by period. Engine's costs.
The programs are solved to a gap of 0 (the shared code stops at 1 in 10,000).
TIED CHOICES, 20 of each: "any largest set" = the same number of strategies, the tie-break drawn at random; "near tie" = the same number AND a tie-break score within 2 % of the best, drawn at random. One draw = one walk through the 24 dates.
Written before any figure of mine: PASS if the committed walk gives 67.6 % (1 point) and 2.119 (0.01); HOLDS if the whole one gives 43.6 % (1 point) and 1.957 (0.01). If the draws spread wider than the claim's gain over the same strategies kept (43.6 against 36.5), "choosing again gives back 7 points" is not told from the luck of the tie-break.
Why this can't leak: at date k every reading stops at window k's last day (research records: at that calendar day); window k+1 is only run."""
import json, os, sys
import choice_again as A; from choice_again import *
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, str(SC / "06_profitability/helper")); import check_profitability as C6      # only idea_regime: reads the regime's name in the plan
CUT = "2026-12-22T11:05:49Z"; RES = lambda k: SC / "04_backtest" / ROWS[k]["run"] / "backtests" / ROWS[k]["id"]; T = pd.Series(range(len(DAYS)), DAYS); REFD = pd.read_csv(SC / "orchestration/combine/portfolios/v28/honest.daily.csv.gz", index_col=0, parse_dates=True).iloc[:, 0]
UNI = sorted(k for k in ROWS if O.REC(k).joinpath("chart_bars.csv.gz").exists() and (RES(k) / "chart_bars.csv.gz").exists() and ROWS[k].get("made_utc", "") <= CUT)
def research(k):
    b = pd.read_csv(RES(k) / "chart_bars.csv.gz", usecols=["coin", "window", "timestamp", "close", "position", "value"]); b["day"] = pd.to_datetime(b.timestamp.str[:10]); d = b.sort_values(["coin", "window", "timestamp"]).groupby(["coin", "window", "day"], as_index=False).last(); d["position"] = d.position.fillna(0.); g = d.groupby(["coin", "window"]); d["ret"] = g.value.pct_change(); d["h"] = g.close.pct_change(); d["pp"] = g.position.shift(1); d["from"] = g.day.shift(1); d = d.dropna(subset=["ret"]).reset_index(drop=True)
    try: name = C6.idea_regime(RES(k))
    except Exception: name = None
    if name:
        bar = ROWS[k]["bar"]; ok = np.array([all(w in q.split() for w in name.split()) for q in REG] + [False]); r = np.full(len(d), -1)
        for c, i in d.groupby("coin").indices.items(): r[i] = regimes(c.removesuffix("USD"), bar)[T[d["from"].iloc[i]].to_numpy()]
        d = d[ok[r]]
    return k, name, d[["day", "coin", "window", "ret", "h", "pp"]]
sr = lambda r: float(r.mean() / r.std(ddof=1) * 365 ** .5) if len(r) > 1 and r.std(ddof=1) > 0 else 0.
def step6(d, day):
    d = d[d.day <= day]
    if len(d) < 30: return False
    m = d.groupby(["window", "day"])[["ret", "h"]].mean(); w = m.index.get_level_values(0); r, h = m.ret.to_numpy(), m.h.dropna().to_numpy(); u = w.unique(); loo = min(sr(r[w != q]) for q in u) if len(u) > 1 else sr(r); p = d.pp.abs().to_numpy() > 1e-9; e = int((p & ~np.r_[False, p[:-1]]).sum()); return sr(r) > 0 and sr(r) - sr(h) > 0 and loo > 0 and e / len(d) >= .01
def ret_of(a): k, ret, *_ = read(a); return k, ret.astype(np.float32)
def data():
    print(len(UNI), "books", flush=True); M = remade()
    with ProcessPoolExecutor(4) as ex:
        Q = {k: (n, d) for k, n, d in ex.map(research, UNI, chunksize=4)}; ends = {k: pd.Timestamp(W[k - 1]["test"]["end"]) for k in range(8, 32)}; pd.to_pickle({k: [x for x in UNI if step6(Q[x][1], q)] for k, q in ends.items()}, C / "step6.pkl"); print("named", sum(n is not None for n, _ in Q.values()), flush=True)
        for kind, m in (("committed", {}), ("whole", M)):
            pd.to_pickle(dict(ex.map(ret_of, [(k, m.get(k)) for k in UNI], chunksize=4)), C / f"ret_{kind}.pkl"); X = load(kind); miss = [k for k in UNI if k not in X]; X.update({r[0]: r[1:] for r in ex.map(small, [(k, m.get(k)) for k in miss])}); pd.to_pickle(X, C / f"walk_{kind}.pkl"); print(kind, len(X), "books not among the 283:", len(miss), flush=True)
def matrix(X, B, K, k):
    """the links of all pairs on windows 1 to k, by whole matrices: one for each set of shared regimes"""
    n = len(K); use = (WIN >= 1) & (WIN <= k); Cm = np.zeros((n, n)); cmp = np.zeros((n, n), bool); need = {}
    for i in range(n):
        for j in range(i + 1, n):
            s = set(B[K[i]]) & set(B[K[j]])
            if s: need.setdefault(tuple(sorted({g for g, _ in s})), []).append((i, j))
    for rs, pr in need.items():
        ix = sorted({v for p in pr for v in p}); at = {v: q for q, v in enumerate(ix)}; s = np.stack([X[K[i]][0][use][:, list(rs)].astype(float).sum(1) for i in ix]); c = np.stack([X[K[i]][1][use][:, list(rs)].astype(int).sum(1) for i in ix]); m = (c > 0).astype(float); a = np.where(c > 0, s / np.maximum(c, 1), 0.) * 100; N = m @ m.T; sx = a @ m.T; sy = sx.T; xx = (a ** 2) @ m.T; xy = a @ a.T
        with np.errstate(all="ignore"): R_ = np.abs((N * xy - sx * sy) / np.sqrt((N * xx - sx ** 2) * (N * xx.T - sy ** 2)))
        for i, j in pr:
            p, q = at[i], at[j]
            if N[p, q] >= 365 and np.isfinite(R_[p, q]): Cm[i, j] = Cm[j, i] = R_[p, q]; cmp[i, j] = cmp[j, i] = True
    return Cm, cmp
def program(K, Cm, cmp, seeds=()):
    """the rule's set (gap 0), then the draws: {name: held}"""
    from scipy.optimize import milp, LinearConstraint as L, Bounds; from scipy.sparse import lil_matrix, csr_matrix, hstack
    n = len(K); E = cmp & (Cm >= .6 - 1e-12); Q = cliques(E); A_ = lil_matrix((max(len(Q), 1), n))
    for r, q in enumerate(Q): A_[r, q] = 1
    A_ = A_.tocsr(); op = {"time_limit": 900, "mip_rel_gap": 0}; b1 = Bounds(0, 1); r = milp(-np.ones(n), constraints=L(A_, -np.inf, 1), integrality=np.ones(n), bounds=b1, options=op); size = int(round(-r.fun)); st = [r.status]; sz = np.ones((1, n)); pr = [(i, j) for i in range(n) for j in range(i + 1, n) if cmp[i, j] and not E[i, j]]; m = len(pr); Z = lil_matrix((max(m, 1), n + m))
    for q, (i, j) in enumerate(pr): Z[q, i] = Z[q, j] = 1; Z[q, n + q] = -1
    pad = lambda M: hstack([csr_matrix(M), csr_matrix((M.shape[0], m))]).tocsr(); cost = np.r_[np.zeros(n), [Cm[i, j] for i, j in pr]]; base = [L(pad(A_), -np.inf, 1), L(Z.tocsr(), -np.inf, 1), L(pad(sz), size, size)]; I = np.r_[np.ones(n), np.zeros(m)]; r = milp(cost, constraints=base, integrality=I, bounds=b1, options=op); st.append(r.status); H = lambda x: [K[i] for i in range(n) if x[i] > .5]; best = float(r.fun); out = {"rule": H(r.x)}
    for s in seeds:
        g = np.random.default_rng(1000 + s).random(n); q = milp(g, constraints=[L(A_, -np.inf, 1), L(sz, size, size)], integrality=np.ones(n), bounds=b1, options=op); out["any", s] = H(q.x); st.append(q.status)
        q = milp(np.r_[g, np.zeros(m)], constraints=[*base, L(cost[None], -np.inf, best * 1.02 + 1e-9)], integrality=I, bounds=b1, options={"time_limit": 30, "mip_rel_gap": .02}); st.append(q.status if q.x is not None else 9); out["near", s] = H(q.x) if q.x is not None else out["rule"]
    return out, size, best, st
def date(a):
    kind, k, seeds = a; X = pd.read_pickle(C / f"walk_{kind}.pkl"); six = set(pd.read_pickle(C / "step6.pkl")[k]); B = {}
    for x in UNI:
        c = X[x][2]; c = c[(c.w >= 1) & (c.w <= k)].groupby(["g", "s"])[["n", "k", "a", "b"]].sum()
        if x not in six or c.empty or step5(x) != "confirmed": continue
        with np.errstate(all="ignore"): m = c.a / c.k; sd = ((c.b - c.k * m ** 2) / (c.k - 1)).clip(lower=0) ** .5; t = m / sd * c.k ** .5
        box = c.n / c.n.sum() >= .1
        if box.any() and not (t[box] <= -2).any(): B[x] = [(int(g), int(s)) for g, s in c.index[box]]
    K = sorted(B, key=lambda x: (ROWS[x].get("made_utc", ""), x)); Cm, cmp = matrix(X, B, K, k); S_, size, best, st = program(K, Cm, cmp, seeds); RT = pd.read_pickle(C / f"ret_{kind}.pkl"); past = (WIN >= 1) & (WIN <= k); nxt = WIN == k + 1; D = {}
    for n, H in S_.items():
        Q = np.stack([X[x][3][past] for x in H], 1); Q = np.nan_to_num(Q[np.isfinite(Q).any(1)]); w = O.T.equal_risk(np.cov(Q.T)); P_ = np.stack([RT[x][nxt] for x in H]); has = np.isfinite(P_).any(0); s = np.tensordot(w, np.nan_to_num(P_), 1); D[n] = pd.Series(np.where(has.any(1), np.where(has, s, 0).sum(1) / np.maximum(has.sum(1), 1), np.nan), DAYS[nxt]).dropna()
    return k, len(K), size, best, st, S_, D
def fig(d): s = O.level(d); sh = lambda a, b: round(float(d[a:b].mean() / d[a:b].std() * 365 ** .5), 3); return {"% a year": s["% a year"], "size": s["size"], "from, to": s["from, to"], "Sharpe": sh("2018", "2026"), "2018-21": sh("2018", "2021"), "2022-24": sh("2022", "2024"), "2025-26": sh("2025", "2026"), "days": len(d)}
def go(kind, seeds):
    f = C / f"walked_{kind}_{len(seeds)}.pkl"
    if f.exists(): return pd.read_pickle(f)
    with ProcessPoolExecutor(4) as ex: r = list(ex.map(date, [(kind, k, seeds) for k in range(31, 7, -1)]))[::-1]
    pd.to_pickle(r, f); return r
def walk():
    held = {int(k): v for k, v in O.HELD.items()}; J = {}; th = json.loads((Path(os.environ["WHO"]).parent / "whole_b.json").read_text())["same strategies held, by step"]
    for kind in ("committed", "whole"):
        r = go(kind, ()); f = A.canon({k: v for k, v in pd.read_pickle(C / f"walk_{kind}.pkl").items() if k in CAND}); c = lambda z: {f.get(q, q) for q in z}; d = pd.concat([x[6]["rule"] for x in r]).sort_index(); J[kind] = fig(d) | {"all to optimality, gap 0": all(all(s == 0 for s in x[4]) for x in r), "admitted, held, on average": [round(float(np.mean([x[1] for x in r])), 1), round(float(np.mean([x[2] for x in r])), 1)]}; J[kind + ": date, admitted, held, shared with v28's replay by name, twins as one, of"] = [[x[0], x[1], x[2], len(set(x[5]["rule"]) & set(held[x[0]])), len(c(x[5]["rule"]) & c(held[x[0]])), len(held[x[0]])] for x in r]
        if kind == "committed": J["committed against honest.daily: largest gap a day, link"] = [float((d - REFD).abs().max()), round(float(d.corr(REFD)), 5)]
        d.to_pickle(C / f"walkday_{kind}.pkl")
    J["theirs, whole, shared with v28's replay"] = th; (O.H / "walk_again.json").write_text(json.dumps(J, indent=1) + "\n"); [print(k, json.dumps(v)) for k, v in J.items()]
def tied():
    J = json.loads((O.H / "walk_again.json").read_text())
    for kind in sys.argv[2:] or ("whole",):
        r = go(kind, tuple(range(20))); rule = pd.concat([x[6]["rule"] for x in r]).sort_index()
        for n, lab in (("any", "any largest set"), ("near", "near tie, score within 2 %")):
            F = [fig(pd.concat([x[6][n, s] for x in r]).sort_index()) for s in range(20)]; q = lambda c: [round(float(np.quantile([z[c] for z in F], a)), 3) for a in (0, .1, .5, .9, 1)]; J[f"{kind}: {lab}, 20 walks: lowest, 1 in 10, middle, 9 in 10, highest"] = {c: q(c) for c in ("% a year", "size", "Sharpe", "2018-21", "2022-24", "2025-26")} | {"names other than the rule's, a date": round(float(np.mean([len(set(x[5][n, s]) - set(x[5]["rule"])) for x in r for s in range(20)])), 1), "the rule's own rank by % a year, of 20": int(sum(z["% a year"] < fig(rule)["% a year"] for z in F)), "solver": sorted({int(s) for x in r for s in x[4]})}
    (O.H / "walk_again.json").write_text(json.dumps(J, indent=1) + "\n"); [print(k, json.dumps(v)) for k, v in J.items() if "20 walks" in k]
if __name__ == "__main__": {"data": data, "walk": walk, "tied": tied}[sys.argv[1]]()

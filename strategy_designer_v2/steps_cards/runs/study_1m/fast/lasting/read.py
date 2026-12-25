"""Lasting, second program: the four readings. Rules in RUN.md, written before.   VENV_PYTHON -W ignore lasting/read.py   -> tables/lasting.json, by_year.csv"""
import json, numpy as np, pandas as pd; from pathlib import Path
H = Path(__file__).resolve().parent; Z = pd.read_pickle("/root/lasting/prep.pkl"); S = pd.read_csv("/root/lasting/twins_step5/later/sample.csv").set_index("key"); X = Z["net"][S.index]; F = S.family; W = S.weight; DR = (S.half == "drawn").to_numpy(); rg = np.random.default_rng(0); YS = range(2020, 2027); out = {}
MK = pd.concat([pd.read_csv(Path(H.parents[5] / "trading-bot/local_data") / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"], index_col=0).close.rename(c) for c in "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR SUI ZEC XMR CRV AAVE INJ LDO ONDO FIL GRT TAO DOGE PEPE".split()], axis=1); MK.index = pd.to_datetime(MK.index, format="ISO8601", utc=True).tz_localize(None).normalize(); MK = MK[~MK.index.duplicated()].sort_index().asfreq("D").pct_change(fill_method=None).mean(axis=1).reindex(X.index)
at = lambda D, c: np.array([Z["at"][k][D][c] for k in S.index], float); sh = lambda V: np.where((c := (~np.isnan(V)).sum(0)) > 0, np.nanmean(V, 0) / np.where(np.nanstd(V, 0) > 0, np.nanstd(V, 0), np.nan), np.nan) * 365 ** .5
def wr(x, w): o = np.argsort(x, kind="stable"); c = np.cumsum(w[o]) - w[o] / 2; r = np.empty(len(x)); r[o] = c; return pd.Series(r).groupby(x).transform("mean").to_numpy()
def link(x, y, w, zs=()):
    k = ~(np.isnan(x) | np.isnan(y)); 
    for z in zs: k &= ~np.isnan(z)
    if k.sum() < 15: return np.nan
    w = w[k]; x, y = wr(x[k], w), wr(y[k], w)
    if len(zs): A = np.c_[np.ones(k.sum()), *[wr(z[k], w) for z in zs]]; q = np.sqrt(w); x, y = [v - A @ np.linalg.lstsq(A * q[:, None], v * q, rcond=None)[0] for v in (x, y)]
    x, y = x - np.average(x, weights=w), y - np.average(y, weights=w); return float((w * x * y).sum() / np.sqrt((w * x * x).sum() * (w * y * y).sum()))
mon = (X.index.year * 12 + X.index.month - 1).to_numpy(); V = X.to_numpy(); um = np.unique(mon); MS = {m: np.stack([np.nansum(V[mon == m], 0), np.nansum(V[mon == m] ** 2, 0), (~np.isnan(V[mon == m])).sum(0)]) for m in um}
def sh_m(ms): q = sum(MS[m] for m in ms); mu = q[0] / np.maximum(q[2], 1); v = q[1] / np.maximum(q[2], 1) - mu ** 2; return np.where(v > 1e-16, mu / np.sqrt(np.maximum(v, 1e-16)), np.nan) * 365 ** .5
yr = {y: [m for m in um if m // 12 == y] for y in range(2016, 2027)}; aft = lambda y: [m for m in um if m // 12 > y]
fams = lambda mask: [np.flatnonzero((F.to_numpy() == f) & mask) for f in F[mask].unique()]
P = {y: np.where(at(f"{y}-12-31", "days") >= 250, at(f"{y}-12-31", "sharpe"), np.nan) for y in range(2019, 2026)}; w0 = W.to_numpy(float)
def dates(mask, n=400):
    idx = np.flatnonzero(mask); Y = {y: sh_m(yr[y + 1]) for y in P}; A = {y: sh_m(aft(y)) for y in P}; f = lambda ix, Y, A: ([link(P[y][ix], Y[y][ix], w0[ix]) for y in P], [link(P[y][ix], A[y][ix], w0[ix]) for y in P]); a, b = f(idx, Y, A); fs = fams(mask); B, C = [], []
    for _ in range(n):
        ix = np.concatenate([fs[i] for i in rg.integers(0, len(fs), len(fs))]); u, v = f(ix, Y, A); B.append([*u, np.mean(u), np.mean(u[-2:]), *v]); dm = {y: list(rg.choice(yr[y], len(yr[y]))) for y in yr}; u, v = f(idx, {y: sh_m(dm[y + 1]) for y in P}, {y: sh_m(list(rg.choice(aft(y), len(aft(y))))) for y in P}); C.append([*u, np.mean(u), np.mean(u[-2:]), *v])
    e = np.maximum(np.nanstd(B, 0), np.nanstd(C, 0)); g = lambda v, e: f"{v:+.2f} ({e:.2f})"; return {"books": {y + 1: int((~np.isnan(P[y][idx]) & ~np.isnan(Y[y][idx])).sum()) for y in P}, "next year": {y + 1: g(v, q) for y, v, q in zip(P, a, e[:7])}, "AVERAGE of the seven": g(np.mean(a), e[7]), "2025 and 2026 together": g(np.mean(a[-2:]), e[8]), "all after": {y: g(v, q) for y, v, q in zip(P, b, e[9:])}}
ALL = np.ones(len(S), bool); out["1"] = {n: dates(m) for n, m in (("every book", ALL), ("drawn alone", DR), ("recorded alone", ~DR))}
# 2
def cut(p, w, ix): k = ix[~np.isnan(p[ix])]; o = k[np.argsort(p[k], kind="stable")]; c = (np.cumsum(w[o]) - w[o] / 2) / w[o].sum(); return [o[c > 2 / 3], o[(c > 1 / 3) & (c <= 2 / 3)], o[c <= 1 / 3]]
year = X.index.year.to_numpy(); mk = MK.to_numpy(); SW = {y: at(f"{y}-12-31", "swing") for y in P}; BE = {}
for y in P: pm = year <= y; m_ = mk[pm]; v = V[pm]; ok = ~np.isnan(m_); BE[y] = np.array([np.cov(q[g], m_[g])[0, 1] / np.var(m_[g]) if (g := ok & ~np.isnan(q)).sum() > 100 else 0. for q in v.T])
def daily(ix, how, once=None):
    """top, middle, bottom, all: the group's days 2020 to 2026"""
    G = np.full((len(V), 4), np.nan)
    for y in P:
        d = (year == y + 1); y0 = once if once else y
        if once and y < once: continue
        g = cut(P[y0], w0, ix); g.append(np.concatenate(g)); Q = V[d]
        if how == "market out": Q = Q - np.outer(np.nan_to_num(mk[d]), BE[y0])
        if how != "equal money": Q = Q / np.where(SW[y0] > 0, SW[y0], np.nan) * .01
        for j, k in enumerate(g): q = Q[:, k]; ww = np.where(np.isnan(q), 0, w0[k]); G[d, j] = np.nansum(q * w0[k], 1) / np.maximum(ww.sum(1), 1e-9)
    return G
def money(mask, how, once=None, n=200):
    idx = np.flatnonzero(mask); G = daily(idx, how, once); u = 1e4 if how == "equal money" else 36500; ys = [y for y in YS if not once or y > once]; N = ("top", "middle", "bottom", "all"); per = {**{str(y): year == y for y in ys}, "hard: 2022, 2025, 2026": np.isin(year, (2022, 2025, 2026)), "all years": np.isin(year, ys)}
    def st(G, r=None): return np.array([[*(np.nanmean(G[d], 0) * u), (np.nanmean(G[d, 0]) - np.nanmean(G[d, 2])) * u] for d in per.values()])
    a = st(G); fs = fams(mask); B = [st(daily(np.concatenate([fs[i] for i in rg.integers(0, len(fs), len(fs))]), how, once)) for _ in range(n)]; T_ = np.c_[G, G[:, 0] - G[:, 2]] * u; C = []
    for d in per.values(): q = pd.DataFrame(T_[d]).groupby(mon[d]); s_, c_ = q.sum().to_numpy(), q.count().to_numpy(); j = rg.integers(0, len(s_), (500, len(s_))); C.append((s_[j].sum(1) / c_[j].sum(1)).std(0))
    e = np.maximum(np.nanstd(B, 0), np.array(C)); t = pd.DataFrame([[f"{v:+.1f} ({q:.1f})" for v, q in zip(x, z)] for x, z in zip(a, e)], index=list(per), columns=[*N, "top less bottom"]); s = {n_: round(float(np.nanmean(G[:, j]) / np.nanstd(G[:, j]) * 365 ** .5), 2) for j, n_ in enumerate(N)}; return t, s
T = []
for n_, m in (("every book", ALL), ("drawn alone", DR), ("recorded alone", ~DR)):
    for how in ("equal money", "equal swing", "market out"):
        for once in ((None, 2021) if n_ == "every book" else (None,)): t, s = money(m, how, once); t.insert(0, "read", f"{n_}, {how}, {'cut once, end 2021' if once else 'cut each year'}"); T.append(t); out.setdefault("2, Sharpe of the group", {})[t["read"].iloc[0]] = s
T = pd.concat(T); T.to_csv(H / "tables/by_year.csv"); print(T.to_string())
# 3
D = "2021-12-31"; y_ = sh_m(aft(2021)); x_ = P[2021]; bar = S.bar.map({"1d": 0., "4h": 1., "1h": 2.}).to_numpy(); things = {"how often it trades": at(D, "trades"), "coins held at once": at(D, "coins"), "daily or shorter bars": bar, "how evenly it earned": at(D, "best10"), "follows or opposes": at(D, "follows"), "the plan's own t": S.own.to_numpy(float), "(beside) cost": at(D, "cost"), "(beside) long side": at(D, "long")}
def rest(mask, zs, x=None, n=300):
    x = x_ if x is None else x; idx = np.flatnonzero(mask); fs = fams(mask); a = link(x[idx], y_[idx], w0[idx], [z[idx] for z in zs]); B = [link(x[i], y_[i], w0[i], [z[i] for z in zs]) for i in (np.concatenate([fs[i] for i in rg.integers(0, len(fs), len(fs))]) for _ in range(n))]; C = []
    for _ in range(n): q = sh_m(list(rg.choice(aft(2021), len(aft(2021))))); C.append(link(x[idx], q[idx], w0[idx], [z[idx] for z in zs]))
    return f"{a:+.2f} ({max(np.nanstd(B), np.nanstd(C)):.2f})"
for n_, m in (("every book", ALL), ("drawn alone", DR), ("recorded alone", ~DR)):
    o = {"nothing taken out": rest(m, [])}; acc = []
    for k, z in things.items():
        if not k.startswith("("): acc.append(z)
        o[k] = {"with the past Sharpe": round(link(x_[m], z[m], w0[m]), 2), "with later": rest(m, [], z), "left when it alone is out": rest(m, [z]), **({"left when it and those above are out": rest(m, list(acc))} if not k.startswith("(") else {})}
    out.setdefault("3", {})[n_] = o
out["3"]["the t with later, once the past Sharpe is out (every book)"] = rest(ALL, [x_], S.own.to_numpy(float))
# 4
E = Z["drawn"]; d = S[DR].copy(); d["conf"] = [E[k]["early"] == "confirmed" for k in d.index]; d["pay"] = [bool(E[k]["mine 2021"] and E[k]["mine 2021"][0]) for k in d.index]; d["later"] = y_[DR]; d["bps"] = [np.nanmean(X[k]["2022":]) * 1e4 for k in d.index]; d["past"] = x_[DR]; G = {"both": d.conf & d.pay, "paying only": d.pay & ~d.conf, "confirmed only": d.conf & ~d.pay, "neither": ~d.conf & ~d.pay}
o = {k: {"books": int(g.sum()), "families": int(d.family[g].nunique()), "past Sharpe": round(float(d.past[g].mean()), 2), "later Sharpe": round(float(d.later[g].mean()), 2), "above 0 later": int((d.later[g] > 0).sum()), "bps a day later, equal money": round(float(d.bps[g].mean()), 2), "later, by year": {y: round(float(np.nanmean(sh_m(yr[y])[DR][g.to_numpy()])), 2) for y in range(2022, 2027)}} for k, g in G.items()}
def dif(a, b, n=1000):
    a, b = a.to_numpy(), b.to_numpy(); f = lambda v, i=slice(None): float(np.nanmean(v[i][a[i]]) - np.nanmean(v[i][b[i]])); v = d.later.to_numpy(); fa = d.family.to_numpy(); fs = [np.flatnonzero(fa == q) for q in np.unique(fa)]; B = [f(v, np.concatenate([fs[i] for i in rg.integers(0, len(fs), len(fs))])) for _ in range(n)]; C = [f(sh_m(list(rg.choice(aft(2021), len(aft(2021)))))[DR]) for _ in range(n)]; return [round(f(v), 2), round(float(np.nanstd(B)), 2), round(float(np.nanstd(C)), 2)]
o["PAYING ONLY less BOTH: difference, error by families, by months"] = dif(G["paying only"], G["both"]); o["paying only less neither"] = dif(G["paying only"], G["neither"]); o["paying less not paying"] = dif(d.pay, ~d.pay); o["confirmed less not"] = dif(d.conf, ~d.conf); o["both less neither"] = dif(G["both"], G["neither"]); o["swing of a book's later Sharpe"] = round(float(d.later.std()), 2); out["4"] = o; d[["family", "conf", "pay", "past", "later", "bps"]].round(3).to_csv(H / "tables/drawn_2021.csv")
(H / "tables/lasting.json").write_text(json.dumps(out, indent=1, default=str) + "\n"); print(json.dumps(out, indent=1, default=str))

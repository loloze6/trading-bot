"""Part 1 of RUN.md: the added coins of moving/'s list (a) against ours, 2022 to 2024.   STUDY_CACHE=/root/study_cache VENV_PYTHON -W ignore later/more/files.py   -> later/more/tables/files.json
Why this can't leak: finished coin-days of the engine; lists, weights and strategies of each window were decided before it; "doubled" only sorts what is over."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; FA = H.parents[1]; sys.path[:0] = [str(FA / "moving")]; import check_judge as C
m, fast = C.m, C.fast; out = {}; x = C.rows(False); x["y"] = x.day.dt.year; T = {k: set(v) for k, v in m.lists()["top12"].items()}; days = pd.date_range(m.A0, "2024-12-31"); Ma, Mf = m.member("a"), m.member("fixed"); OUR = set(m.OURS)
S = pd.read_csv(FA / "spread/by_coin.csv", index_col=0)[["2022", "2023", "2024", "2025"]].map(lambda v: float(str(v).split(" ")[0]) if pd.notna(v) else np.nan).bfill(axis=1); S.index = ["1000PEPE" if c == "PEPE" else c for c in S.index]; K = {2022: 1.6, 2023: 1.4, 2024: 1.}
x["c"] = [(S.at[c, str(y)] if c in OUR else (9.5 if c in T[q] else 15.) * K[y]) * 1e-4 * .82 for c, y, q in zip(x.coin, x.y, x.q)]; x["c26"] = [a if c in OUR else 26e-4 * .82 for a, c in zip(x.c, x.coin)]
def on(M): s = M.stack(); at = pd.MultiIndex.from_frame(x[["day", "coin"]]); w = M.shift(1, fill_value=False).stack(); return s.reindex(at).fillna(False).to_numpy(bool), w.reindex(at).fillna(False).to_numpy(bool)
Madd = Ma & ~pd.DataFrame({c: c in OUR for c in Ma}, Ma.index); Mall = Mf | Madd
def cells(M, cost="c"):
    now, was = on(M); z = x[now]; w = was[now]; t = z.turn + z.prev_pos.abs() * ~w; return pd.DataFrame({"day": z.day, "coin": z.coin, "g": z.ret + z.turn * z.e, "f": z.prev_pos * z.f, "t": t, "cost": t * z[cost]}).groupby(["day", "coin"])[["g", "f", "t", "cost"]].sum()
D = {n: cells(M) for n, M in (("ours", Mf), ("added", Madd))}; print({n: (d.index.get_level_values(1).nunique(), len(d)) for n, d in D.items()})
PX = {c: pd.read_csv(m.B.DATA / f"kraken_{c}USD_1d.csv", usecols=["timestamp", "close"], parse_dates=["timestamp"], index_col=0).close for c in sorted(set(x.coin))}
def kind(c, a):
    p = PX[c].loc[a - pd.Timedelta("1D"):a + pd.offsets.MonthEnd(0)]
    if len(p) < 2 or p.index[0] >= a: return "no price before"
    u = p.max() / p.iloc[0]; return "doubled" if u >= 2 else "rose 50 to 100 %" if u >= 1.5 else "the rest"
G = {}
for n, d in D.items():
    z = d.reset_index(); z["m"] = z.day.dt.to_period("M").dt.start_time; g = z.groupby(["m", "coin"]).agg(g=("g", "sum"), f=("f", "sum"), t=("t", "sum"), cost=("cost", "sum"), days=("g", "size")).reset_index(); g["net"] = g.g - g.f - g.cost; g["kind"] = [kind(c, a) for c, a in zip(g.coin, g.m)]; g["y"] = g.m.dt.year; G[n] = g
def show(n, t): t = pd.DataFrame(t); print("\n" + n + "\n", t.to_string()); out[n] = json.loads(t.to_json(orient="index"))
KS = ("doubled", "rose 50 to 100 %", "the rest", "no price before"); show("1. Coin-months", {f"{n}, {k}": {"coin-months": len(q), "of 100": round(100 * len(q) / len(g), 1), "bot above 0": f"{int((q.net > 0).sum())}", "part of the net gain, %": round(100 * q.net.sum() / g.net.sum()), "net, % of a share a coin-month": round(100 * q.net.mean(), 2), "before costs, bps a dollar": round(1e4 * q.g.sum() / q.t.sum(), 1), "net, bps a dollar": round(1e4 * q.net.sum() / q.t.sum(), 1), "cost paid, bps a dollar": round(1e4 * q.cost.sum() / q.t.sum(), 1)} for n, g in G.items() for k in KS for q in [g[g.kind == k]] if len(q)})
show("1. Doublings by year: number, bot above 0", {n: {str(y): f"{int((g[(g.y == y)].kind == 'doubled').sum())}, {int((g[(g.y == y) & (g.kind == 'doubled')].net > 0).sum())}" for y in K} for n, g in G.items()})
def euros(g):
    yr = g.days.sum() / 365; o = {f"from {k}": round(1000 * g[g.kind == k].net.sum() / yr, 1) for k in KS[:3]}; pc = g.groupby("coin").agg(net=("net", "sum"), days=("days", "sum")); w = 1000 * pc.net / (pc.days / 365); r = np.random.default_rng(0); b = [1000 * pc.net.iloc[i].sum() / (pc.days.iloc[i].sum() / 365) for i in (r.integers(0, len(pc), len(pc)) for _ in range(2000))]
    return {"coin-years": round(yr, 1), "coins": len(pc), **o, "all": round(1000 * g.net.sum() / yr, 1), "error over coins": round(float(np.std(b)), 1), "of which costs": round(-1000 * g.cost.sum() / yr, 1), "funding": round(-1000 * g.f.sum() / yr, 1), "coins above 0": f"{int((pc.net > 0).sum())} of {len(pc)}"}
show("2. 1,000 euros on one coin for a year", {f"{n}, {y}": euros(g if y == "all" else g[g.y == y]) for n, g in G.items() for y in ("all", 2022, 2023, 2024)})
A = G["added"]; ac = A.groupby("coin").agg(net=("net", "sum"), days=("days", "sum"), dbl=("kind", lambda k: int((k == "doubled").sum()))); ac["euros a year"] = (1000 * ac.net / ac.days * 365).round(); ac = ac.sort_values("net"); print("added coins, lowest and highest (net = shares of its money):", ac.round(3).iloc[[*range(5), *range(-5, 0)]].to_string()); out["added, coin by coin"] = json.loads(ac.round(4).to_json(orient="index"))
def book(M, cost="c"): d = cells(M, cost); s = d.groupby(level=0).sum(); n = d.groupby(level=0).size(); s = s.div(n, axis=0).reindex(days).fillna(0); s["net"] = s.g - s.f - s.cost; return s, n.reindex(days).fillna(0)
sh = lambda v: float(v.mean() / v.std() * 365 ** .5); fall = lambda v: float(1 - ((1 + v).cumprod() / (1 + v).cumprod().cummax()).min())
def line(b): s, n = b; return {"sharpe": round(sh(s.net), 2), **{str(y): round(sh(v), 2) for y, v in s.net.groupby(s.index.year)}, "% a year": round(36500 * s.net.mean(), 2), "swing % a year": round(100 * s.net.std() * 365 ** .5, 2), "worst fall %": round(100 * fall(s.net), 1), "worst fall at the swing of ours %": None, "net bps a dollar": round(1e4 * s.net.sum() / s.t.sum(), 1), "traded a day / account": round(float(s.t.mean()), 4), "coins a day": round(float(n.mean()), 1)}
B = {"ours": book(Mf), "ours and the added": book(Mall), "the added alone": book(Madd), "ours and the added, those at 26 bps": book(Mall, "c26"), "list (a)": book(Ma)}; L = {k: line(b) for k, b in B.items()}; sw = B["ours"][0].net.std()
for k, b in B.items(): v = b[0].net; L[k]["worst fall at the swing of ours %"] = round(100 * fall(v * sw / v.std()), 1)
show("3. Books, equal shares over the coins of the day", L); r = np.random.default_rng(0); nb = len(days) // 30
def less(a, b, k=None): v = np.c_[B[a][0].net, B[b][0].net]; v = v if k is None else v[days.year == k]; n = len(v) // 30; v = v[:n * 30].reshape(n, 30, 2); z = lambda q: q.mean(0) / q.std(0) * 365 ** .5; X = [np.subtract(*z(v[r.integers(0, n, n)].reshape(-1, 2))) for _ in range(4000)]; return {"difference": round(float(np.subtract(*z(v.reshape(-1, 2)))), 2), "error": round(float(np.std(X)), 2), "5 to 95": [round(float(u), 2) for u in np.quantile(X, [.05, .95])], "under 0, of 100": round(100 * float(np.mean(np.array(X) < 0)), 1)}
show("3. Ours and the added less ours, Sharpe", {str(k or "all"): less("ours and the added", "ours", k) for k in (None, 2022, 2023, 2024)}); w = lambda n: B[n][0].net.resample("7D").sum(); out["link of weeks, ours with the added"] = round(float(w("ours").corr(w("the added alone"))), 2); print("link of weeks, ours with the added", out["link of weeks, ours with the added"]); (H / "tables/files.json").write_text(json.dumps(out, indent=1) + "\n")

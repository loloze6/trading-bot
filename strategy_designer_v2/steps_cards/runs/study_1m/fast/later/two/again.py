"""The deciding line made again by other code, from the committed day files and the match only; then without each year, and by the side held.   VENV_PYTHON -W ignore later/two/again.py
Why this can't leak: reads finished days up to 2026-08-31 only; chooses nothing."""
import json; from pathlib import Path; import numpy as np, pandas as pd
T = Path(__file__).resolve().parent / "tables"; M = json.loads((T / "match.json").read_text())["match"]; r = {}
W = pd.DataFrame([(q, g, a, 1 / len(cs), c) for q, m in M.items() for c, al in m.items() if al for g, cs in (("bot", [c]), ("alike", al)) for a in cs], columns=["q", "g", "coin", "share", "for"])
nq = W[W.g == "bot"].groupby("q").size(); X = []
for p in ("v8", "v28"):
    d = pd.read_csv(T / f"days_{p}.csv.gz"); t = pd.to_datetime(d.day); d["q"] = [f"{y}-{3 * k - 2:02d}-01" for y, k in zip(t.dt.year, t.dt.quarter)]; d["p"] = p; X.append(d.merge(W, on=["q", "coin"]))
X = pd.concat(X); assert X.day.max() <= "2026-08-31"; X["v"] = X.net * X.share; X["book"] = X.v / X.q.map(nq); days = pd.date_range("2022-01-01", "2026-08-31").strftime("%Y-%m-%d")
sd = X.groupby(["p", "g", "day"]).book.sum().unstack().reindex(columns=days).fillna(0).std(axis=1); K = {("v28", g): sd["v8", g] / sd["v28", g] for g in ("bot", "alike")}; X["v"] *= [K.get(k, 1.) for k in zip(X.p, X.g)]; X["y"] = X.day.str[:4]
nd = pd.Series({d: nq.get(f"{d[:4]}-{(int(d[5:7]) - 1) // 3 * 3 + 1:02d}-01", 0) for d in days}); yd = nd.groupby(nd.index.str[:4]).sum(); X["s"] = X.v * X.p.map({"v28": 1, "v8": -1}); X["side"] = np.sign(X.held).map({1.: "long", -1.: "short", 0.: "flat (cost of leaving)"})
for g in ("alike", "bot"):
    x = X[X.g == g]; a = x.groupby("y").s.sum(); r[f"lead, {g}"] = {"all": 365e3 * a.sum() / yd.sum(), **{f"without {y}": 365e3 * (a.sum() - a[y]) / (yd.sum() - yd[y]) for y in a.index}}
    for p in ("v8", "v28"): r[f"{p}, {g}, by side held"] = (365e3 * x[x.p == p].groupby(["y", "side"]).v.sum().unstack().div(yd, axis=0)).round(1).to_dict("index") | {"all": (365e3 * x[x.p == p].groupby("side").v.sum() / yd.sum()).round(1).to_dict()}
x = X[X.g == "alike"]; c = 365e3 * x.groupby("for").s.sum() / yd.sum(); r["alike lead, the bot's coin whose alike ones bring most and least"] = {k: round(v, 1) for k, v in pd.concat([c.nlargest(4), c.nsmallest(4)]).items()}; r["alike lead, coins of the bot above 0"] = f"{(c > 0).sum()} of {len(c)}"
(T / "again.json").write_text(json.dumps(r, indent=1, default=float) + "\n"); print(json.dumps(r, indent=None, default=lambda v: round(float(v), 1)).replace("], ", "],\n").replace('}, "', '},\n"'))
def err(z, n=1000):
    a = z.pivot_table(index="q", columns="for", values="s", aggfunc="sum").fillna(0); d = z[["q", "for"]].drop_duplicates(); d["n"] = d.q.map(nd.groupby([f"{i[:4]}-{(int(i[5:7]) - 1) // 3 * 3 + 1:02d}-01" for i in nd.index]).size()); d = d.pivot(index="q", columns="for", values="n").reindex_like(a).fillna(0).to_numpy(); a = a.to_numpy(); g = np.random.default_rng(1)
    return 365e3 * a.sum() / d.sum(), float(np.std([365e3 * a[np.ix_(i, j)].sum() / d[np.ix_(i, j)].sum() for _ in range(n) for i, j in [(g.integers(0, len(a), len(a)), g.integers(0, a.shape[1], a.shape[1]))]]))
r["lead with its error"] = {g: {n: "%.1f (%.1f)" % err(X[(X.g == g) & k]) for n, k in (("all", X.y > "0"), ("without 2022", X.y != "2022"), ("without 2022 and 2023", X.y > "2023"))} for g in ("alike", "bot")}; (T / "again.json").write_text(json.dumps(r, indent=1, default=float) + "\n"); print(r["lead with its error"])

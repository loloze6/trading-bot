"""The lead of v28 over v8 once a portfolio's strategies are netted (added after the full reading, beside it, does not replace the deciding line).   VENV_PYTHON -W ignore later/two/lead_net.py   -> tables/lead_net.json
Alike coins: the one cost scale (no measure of theirs). The bot's coins: same quarters, the scale and their own measured cost. v28 at v8's swing, made again for each cost. Errors: coins and quarters drawn again together.
Why this can't leak: finished days up to 2026-08-31 only; chooses nothing."""
import json; from pathlib import Path; import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; T = H / "tables"; J = json.loads((T / "match.json").read_text()); M, TAB = J["match"], J["table"]; near = json.loads((T / "net.json").read_text())["the 5 coins not measured: mean of the 3 measured coins whose books look the most alike"]
m = pd.read_csv(H.parents[1] / "spread/by_coin.csv", index_col=0)[["2022", "2023", "2024", "2025", "2026"]].map(lambda v: float(str(v).split("±")[0]) if isinstance(v, str) else np.nan).bfill(axis=1)
for c, n in near.items(): m.loc[c] = m.loc[n].mean()
W = pd.DataFrame([(q, g, a, 1 / len(cs), c) for q, k in M.items() for c, al in k.items() if al for g, cs in (("bot", [c]), ("alike", al)) for a in cs], columns=["q", "g", "coin", "share", "for"]); nq = W[W.g == "bot"].groupby("q").size(); X = []; N = pd.read_csv(T / "net_traded.csv.gz")
for p in ("v8", "v28"): d = pd.read_csv(T / f"days_{p}.csv.gz").merge(N[N.portfolio == p], on=["day", "coin"], validate="1:1"); d["q"] = [f"{x[:4]}-{(int(x[5:7]) - 1) // 3 * 3 + 1:02d}-01" for x in d.day]; X.append(d.assign(p=p))
X = pd.concat(X); X["y"] = X.day.str[:4]; X["rate"] = [(9.5 if k < 12 else 15 if k < 25 else 20 if k < 60 else 25) * {"2022": 1.6, "2023": 1.4}.get(y, 1.) * .82 for k, y in zip((TAB[q][c][1] for q, c in zip(X.q, X.coin)), X.y)]; X["own"] = [m.at[c, y] if c in m.index else np.nan for c, y in zip(X.coin, X.y)]; X["b"] = X.net + X.alone * X.rate / 1e4; X = X.merge(W, on=["q", "coin"]); days = pd.date_range("2022-01-01", "2026-08-31").strftime("%Y-%m-%d"); nd = pd.Series([f"{x[:4]}-{(int(x[5:7]) - 1) // 3 * 3 + 1:02d}-01" for x in days]).value_counts(); out = {}
def lead(x, cost, t):
    x = x.assign(v=(x.b - x[t] * x[cost] / 1e4) * x.share); s = (x.v / x.q.map(nq)).groupby([x.p, x.day]).sum().unstack().reindex(columns=days).fillna(0).std(axis=1); k = s["v8"] / s["v28"]; x["v"] *= np.where(x.p == "v28", k, -1); r = {"v28 multiplied by": round(float(k), 3)}
    for n, b in (("2022-26", x.y > ""), ("2022-24", x.y < "2025"), ("2025-26", x.y > "2024"), ("without 2022", x.y > "2022"), *((y, x.y == y) for y in ("2022", "2023", "2024", "2025", "2026"))):
        a = x[b].pivot_table(index="q", columns="for", values="v", aggfunc="sum"); d = a.notna().mul(nd.reindex(a.index), axis=0).to_numpy(float); a = a.fillna(0).to_numpy(); g = np.random.default_rng(2); r[n] = "%.1f (%.1f)" % (365e3 * a.sum() / d.sum(), np.std([365e3 * a[np.ix_(i, j)].sum() / d[np.ix_(i, j)].sum() for _ in range(1000) for i, j in [(g.integers(0, len(a), len(a)), g.integers(0, a.shape[1], a.shape[1]))]]))
    return r
for g, cs in (("alike", ("rate",)), ("bot", ("rate", "own"))):
    for c in cs:
        for t in ("alone", "most", "least"): out[f"{g}, {'one scale' if c == 'rate' else 'own measured cost'}, {t}"] = lead(X[X.g == g], c, t)
(T / "lead_net.json").write_text(json.dumps(out, indent=1) + "\n"); print(pd.DataFrame(out).T.to_string())

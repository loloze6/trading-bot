"""Dig 22 `own_part`: the one reading, by RUN.md.   VENV_PYTHON -W ignore own_part/read.py shuffled | real   -> read_shuffled.json, read.json, read.md
`shuffled` first: if a link there is over 2 errors from 0, `real` refuses to run.
Position of a day = forecast centred that day / s, all held to 1 account in absolute value. Its turnover for a hold of h: h books side by side, one made anew each day and kept h days (positions averaged over h days): dollars traded a day, drift left out.
Why this can't leak: reads sayings already made; the costs are of the year."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent)); import build as B
H, F = B.H, B.F; K = {2021: 68, 2022: 72, 2023: 73, 2024: 58, 2025: 51, 2026: 60}; HARD = (2022, 2025, 2026); BLOCK = 20
M = pd.read_csv(F / "spread/by_coin.csv", index_col=0)[["2022", "2023", "2024", "2025", "2026"]].map(lambda v: float(v.split("±")[0]) / 1e4 if isinstance(v, str) else np.nan).bfill(axis=1); OWN = {(c, int(y)): v for c, z in M.iterrows() for y, v in z.items() if v == v}
def cost(p, y): return OWN.get((B.base(p.replace("OLDUSDT", "USDT")), max(y, 2022)), 26e-4 if y < 2024 else 18e-4)
def daily(T, s, col):
    """rank link and plain link a day"""
    d = pd.DataFrame({"day": T.day, "s": s, "y": T[col]}).dropna(); g = d.groupby("day"); d["rs"], d["ry"] = g.s.rank(), g.y.rank(); c = lambda a, b: (lambda x, z: (x * z).groupby(d.day).sum() / ((x ** 2).groupby(d.day).sum() * (z ** 2).groupby(d.day).sum()) ** .5)(d[a] - d[a].groupby(d.day).transform("mean"), d[b] - d[b].groupby(d.day).transform("mean")); return pd.DataFrame({"ranks": c("rs", "ry"), "money": c("s", "y")}).dropna()
def err(x, n=2000):
    v = x.to_numpy(); k = max(1, len(v) // BLOCK); b = [v[i * len(v) // k:(i + 1) * len(v) // k] for i in range(k)]; su, le = np.array([z.sum() for z in b]), np.array([len(z) for z in b]); i = np.random.default_rng(0).integers(0, k, (n, k)); return float((su[i].sum(1) / le[i].sum(1)).std())
def spans(ix): y = ix.year; return {**{str(a): y == a for a in range(2021, 2027)}, "2022, 2025, 2026": np.isin(y, HARD), "2022-26": y >= 2022}
def links(T, s, h, col="y"): L = daily(T, s, f"{col} {h}"); return {n: {k: [round(float(L[k][m].mean()), 4), round(err(L[k][m]), 4)] for k in L} | {"days": int(m.sum())} for n, m in spans(L.index).items() if m.any()}
def book(T, s, h):
    d = pd.DataFrame({"day": T.day, "pair": T.pair, "s": s, "sw": T.s, "raw": T[f"raw {h}"]}).dropna(subset=["s"]); d["w"] = (d.s - d.groupby("day").s.transform("mean")) / d.sw; d["w"] /= d.w.abs().groupby(d.day).transform("sum"); w = d.pivot(index="day", columns="pair", values="w").asfreq("D").fillna(0.); a = w.rolling(h, min_periods=1).mean(); tr = a.diff().abs(); y = a.index.year; co = pd.DataFrame({p: [cost(p, q) for q in range(2021, 2027)] for p in a}, range(2021, 2027)); paid = (tr * co.loc[y].to_numpy()).sum(axis=1)
    d["gain"] = d.w * d.raw; g = d.groupby("day").gain.sum(min_count=1); return pd.DataFrame({"traded": tr.sum(axis=1), "held": a.abs().sum(axis=1), "paid": paid, "gain": g})      # gain: over h days, of the book made that day
def need(b, h):
    """link to pay, link of Sharpe 1, at the turnover it had and with a fresh forecast each period, by span"""
    o = {}
    for n, m in spans(b.index).items():
        q = b[m].dropna()
        if len(q) < 60: continue
        sw = float(q.gain.std()); c = float(q.paid.sum() / q.traded.sum()); k = float(np.mean([K[y] for y in q.index.year])); ann = 1 / (k * 365 / h) ** .5; root = k ** .5; turn = float(q.paid.mean()) * h / float(q.held.mean()); fresh = 1.128 * c
        # a book of link L earns L x root K x swing over h (finding 94): L that pays = cost of a period / (root K x swing)
        o[n] = {"cost of a dollar, bps": round(1e4 * c, 1), "traded a day, of 1 held": round(float(q.traded.mean() / q.held.mean()), 3), "swing over h, %": round(100 * sw, 2), "to pay": round(turn / (root * sw), 4), "for Sharpe 1": round(turn / (root * sw) + ann, 4), "to pay, fresh": round(fresh / (root * sw), 4), "for Sharpe 1, fresh": round(fresh / (root * sw) + ann, 4), "gain a dollar traded before cost, bps": round(1e4 * float(q.gain.mean() / h / q.traded.mean()), 1)}
    return o
def exchanged(T, s, h, n=500):
    """the same sayings against targets of whole coins exchanged at random, one exchange a quarter"""
    d = pd.DataFrame({"day": T.day, "pair": T.pair, "s": s, "y": T[f"y {h}"]}).dropna(); d = d[d.day >= "2022-01-01"]; parts = []
    for _, q in d.groupby(d.day.dt.to_period("Q")): S, Y = (q.pivot(index="day", columns="pair", values=v) for v in ("s", "y")); r = lambda x: (lambda z: z.sub(z.mean(axis=1), axis=0).div(z.std(axis=1), axis=0).fillna(0).to_numpy())(x.rank(axis=1)); c = lambda x: x.sub(x.mean(axis=1), axis=0).div(x.std(axis=1), axis=0).fillna(0).to_numpy(); parts.append((r(S), r(Y), c(S), c(Y), S.notna().sum(axis=1).to_numpy()))
    g = np.random.default_rng(1); out = np.zeros((n, 2)); days = sum(len(p[4]) for p in parts)
    for i in range(n):
        for a, b, e, f, m in parts: j = g.permutation(a.shape[1]); out[i] += [((a * b[:, j]).sum(1) / m).sum(), ((e * f[:, j]).sum(1) / m).sum()]
    out /= days; return {"ranks": [round(float(np.percentile(out[:, 0], q)), 4) for q in (2.5, 50, 97.5)], "money": [round(float(np.percentile(out[:, 1], q)), 4) for q in (2.5, 50, 97.5)]}
def sides(T, s, h, n=20):
    d = pd.DataFrame({"day": T.day, "s": s, "raw": T[f"raw {h}"]}).dropna(); g = d.groupby("day").s; d["b"], d["t"] = g.rank(), g.rank(ascending=False); a, z = (d.raw.where(d[k] <= n).groupby(d.day).mean() / h * 1e4 for k in ("t", "b")); m = d.raw.groupby(d.day).mean() / h * 1e4; return {k: {"best 20, bps a day": [round(float(x[v].mean()), 1), round(err(x[v]), 1)] for x in (a,)} | {"worst 20": [round(float(z[v].mean()), 1), round(err(z[v]), 1)], "all": round(float(m[v].mean()), 1)} for k, v in spans(a.index).items()}
def passes(o): f, r = o["links"], o["need"]; a, z = f["2022-26"], f["2022, 2025, 2026"]; l = o["one day late"]["2022-26"]; c = {k: {"reaches the line of Sharpe 1, 2022-26": a[k][0] >= r["2022-26"]["for Sharpe 1"], "pays in 2022, 2025, 2026": z[k][0] >= r["2022, 2025, 2026"]["to pay"], "over 2.4 errors": a[k][0] > 2.4 * a[k][1], "half left one day late": l[k][0] >= .5 * a[k][0] > 0} for k in ("ranks", "money")}; return c | {"PASSES": all(all(v.values()) for v in c.values())}
def main(what):
    T = pd.read_pickle(B.O / "rows.pkl")
    if what == "shuffled":
        J = {}; bad = []
        for sd in (1, 2, 3):
            Z = pd.read_pickle(B.O / f"said_shuffled{sd}.pkl")
            for h in B.HS: J[f"{h} days, seed {sd}"] = x = links(T, Z[h]["said"], h); bad += [(h, sd, k, x["2022-26"][k]) for k in ("ranks", "money") if abs(x["2022-26"][k][0]) > 2 * x["2022-26"][k][1]]
        J["over 2 errors"] = bad; (H / "read_shuffled.json").write_text(json.dumps(J, indent=1) + "\n"); print(json.dumps({k: (v["2022-26"] if isinstance(v, dict) else v) for k, v in J.items()}, indent=0)); return
    s = json.loads((H / "read_shuffled.json").read_text()); assert not s["over 2 errors"] or "--said" in sys.argv, f"the chain taught on nothing says something: {s['over 2 errors']}"
    Z = pd.read_pickle(B.O / "said_real.pkl"); J = {}
    for h in B.HS:
        x = Z[h]["said"]; b = book(T, x, h); W = Z[h]["weights"]; fam = W.groupby(lambda c: c.split(":")[0]).sum(); o = {"links": links(T, x, h), "one day late": links(T, x, h, "late"), "need": need(b, h), "coins exchanged at random, 2.5, 50, 97.5 of 100": exchanged(T, x, h), "sides": sides(T, x, h), "weight by family and year": {str(y): fam.loc[:, [c for c in fam if c.year == y]].mean(axis=1).round(3).to_dict() for y in range(2021, 2027)}, "ten heaviest signals": W.mean(axis=1).sort_values(ascending=False).head(10).round(3).to_dict(), "link of ranks and money 2022-26 with a family hidden": {k: [links(T, v, h)["2022-26"][q][0] for q in ("ranks", "money")] for k, v in Z[h]["hidden"].items()}}; o["verdict"] = passes(o); J[f"{h} days"] = o
    (H / "read.json").write_text(json.dumps(J, indent=1, default=float) + "\n"); print(json.dumps(J, indent=0, default=float))
if __name__ == "__main__": main(sys.argv[1])

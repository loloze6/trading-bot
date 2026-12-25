"""Dig 22 `own_part`: the one reading, by RUN.md.   VENV_PYTHON -W ignore own_part/read.py shuffled | real   -> read_shuffled.json, read.json, read.md
`shuffled` first: if a link there is over 2 errors from 0, `real` refuses to run.
Position of a day = forecast centred that day / s, all held to 1 account in absolute value. For a hold of h: h books side by side, one made anew each day and kept h days (positions averaged over h days); the PAPER BOOK earns the coins' daily own parts (build.share: covered by the average coin) from the next day; drift inside a day left out.
Money link, over all days of a span: sum f y / root(sum f2 x sum y2), both centred by day, y uncut. Errors: blocks of 20 and of 60 days drawn again; the wider is written.
Why this can't leak: reads sayings already made; the costs are of the year."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent)); import build as B
H, F = B.H, B.F; HARD = (2022, 2025, 2026)
M = pd.read_csv(F / "spread/by_coin.csv", index_col=0)[["2022", "2023", "2024", "2025", "2026"]].map(lambda v: float(v.split("±")[0]) / 1e4 if isinstance(v, str) else np.nan).bfill(axis=1); OWN = {(c, int(y)): v for c, z in M.iterrows() for y, v in z.items() if v == v}
def cost(p, y): return OWN.get((B.base(p.replace("OLDUSDT", "USDT")), max(y, 2022)), 26e-4 if y < 2024 else 18e-4)
def daily(T, s, col):
    """a line a day: the rank link; the sums of f y, f f, y y"""
    d = pd.DataFrame({"day": T.day, "f": s, "y": T[col].astype(float)}).dropna(); g = d.groupby("day"); c = lambda x: x - x.groupby(d.day).transform("mean"); a, b, f, y = c(g.f.rank()), c(g.y.rank()), c(d.f), c(d.y); t = lambda x: x.groupby(d.day).sum(); return pd.DataFrame({"ranks": t(a * b) / (t(a * a) * t(b * b)) ** .5, "fy": t(f * y), "ff": t(f * f), "yy": t(y * y)}).dropna()
def two(L): return float(L.ranks.mean()), float(L.fy.sum() / (L.ff.sum() * L.yy.sum()) ** .5)
def err(L, f, n=2000):
    """f: table of sums a day -> figures; the wider spread of 20- and 60-day blocks drawn again"""
    V = L.to_numpy(); out = []
    for size in (20, 60):
        k = max(2, len(V) // size); b = np.array([V[i * len(V) // k:(i + 1) * len(V) // k].sum(0) for i in range(k)]); m = np.array([(i + 1) * len(V) // k - i * len(V) // k for i in range(k)]); i = np.random.default_rng(0).integers(0, k, (n, k)); out.append(np.std(f(b[i].sum(1), m[i].sum(1)), axis=1))
    return np.max(out, axis=0)
def spans(ix): y = ix.year; return {**{str(a): y == a for a in range(2021, 2027)}, "2022, 2025, 2026": np.isin(y, HARD), "2022-26": y >= 2022}
def links(T, s, h, col="y", only=None):
    L = daily(T if only is None else T[only], s if only is None else s[only], f"{col} {h}"); out = {}
    for n, m in spans(L.index).items():
        if m.sum() < 40: continue
        a = two(L[m]); e = err(L[m], lambda S, k: np.array([S[:, 0] / k, S[:, 1] / (S[:, 2] * S[:, 3]) ** .5])); out[n] = {"ranks": [round(a[0], 4), round(float(e[0]), 4)], "money": [round(a[1], 4), round(float(e[1]), 4)], "days": int(m.sum())}
    return out
def bets(BK, h):
    """separate bets of a stretch of h days, own parts end to end, by year (breadth/count.py's estimator)"""
    sys.path.insert(0, str(F / "breadth")); import count as ct; own, inn, real, out = BK["own"], BK["in"], BK["real"], {}
    for y in range(2021, 2027):
        m = own.index.year == y; k = [p for p in own if inn.loc[m, p].mean() >= .5 and real.loc[m, p].notna().mean() >= .95]; x = own.loc[m, k]; v = []
        for o in range(h): z = x.iloc[o:]; z = z.iloc[:len(z) // h * h].to_numpy(); z = z.reshape(-1, h, z.shape[1]).sum(1); v.append(ct.K(z, 40 if h == 1 else 20, np.random.default_rng(o)))
        out[y] = float(np.mean(v))
    return out
def paper(T, s, h, BK):
    d = pd.DataFrame({"day": T.day, "pair": T.pair, "s": s, "sw": T.s}).dropna(); d["w"] = (d.s - d.groupby("day").s.transform("mean")) / d.sw; d["w"] /= d.w.abs().groupby(d.day).transform("sum"); own = BK["own"]; w = d.pivot(index="day", columns="pair", values="w").reindex(index=own.index[own.index >= d.day.min()], columns=own.columns).fillna(0.); a = w.rolling(h, min_periods=1).mean(); tr = a.diff().abs(); tr.iloc[0] = a.iloc[0].abs(); yr = range(2021, 2027); co = pd.DataFrame({p: [cost(p, q) for q in yr] for p in a}, yr)
    return pd.DataFrame({"gain": (a.shift(1) * own.loc[a.index]).sum(axis=1), "traded": tr.sum(axis=1).shift(1), "paid": (tr * co.loc[a.index.year].to_numpy()).sum(axis=1).shift(1), "held": a.abs().sum(axis=1).shift(1), "period": sum(own.loc[a.index].shift(-k) for k in range(1, h + 1)).mul(w).sum(axis=1, min_count=1)}).iloc[1:]
def need(b, h, K):
    """the line to pay and the line of Sharpe 1, for a link; and the paper book itself, by span"""
    o = {}; sr = lambda x: float(x.mean() / x.std() * 365 ** .5)
    for n, m in spans(b.index).items():
        q = b[m].dropna(subset=["gain", "traded"])
        if len(q) < 60: continue
        sw = float(q.period.std()); c = float(q.paid.sum() / q.traded.sum()); k = float(np.mean([K[y] for y in q.index.year])); ann = 1 / (k * 365 / h) ** .5; pay = lambda t: t / (k ** .5 * sw); own, new = float(q.paid.mean()) * h / float(q.held.mean()), 1.128 * c; g = q.assign(net=q.gain - q.paid, half=q.gain - 1.5 * q.paid)
        e = err(g[["net"]].assign(sq=g.net ** 2), lambda S, z: np.array([(lambda mu: mu / (S[:, 1] / z - mu ** 2) ** .5 * 365 ** .5)(S[:, 0] / z)]))
        o[n] = {"separate bets": round(k, 1), "cost of a dollar, bps": round(1e4 * c, 1), "traded a day, of 1 held": round(float(q.traded.mean() / q.held.mean()), 3), "swing over h of 1 held, %": round(100 * sw, 2), "link to pay": round(pay(own), 4), "link for Sharpe 1": round(pay(own) + ann, 4), "to pay, fresh": round(pay(new), 4), "for Sharpe 1, fresh": round(pay(new) + ann, 4), "PAPER BOOK: Sharpe before cost": round(sr(g.gain), 2), "after": [round(sr(g.net), 2), round(float(e[0]), 2)], "after 1.5 times": round(sr(g.half), 2), "gain a dollar traded before cost, bps": round(1e4 * float(q.gain.sum() / q.traded.sum()), 1), "bps a day of 1 held, before and after": [round(1e4 * float(x.mean()), 2) for x in (g.gain, g.net)]}
    return o
def exchanged(T, s, h, n=500):
    """the same sayings against targets of whole coins exchanged at random, one exchange a quarter"""
    d = pd.DataFrame({"day": T.day, "pair": T.pair, "s": s, "y": T[f"y {h}"]}).dropna(); d = d[d.day >= "2022-01-01"]; parts = []
    for _, q in d.groupby(d.day.dt.to_period("Q")): S, Y = (q.pivot(index="day", columns="pair", values=v) for v in ("s", "y")); r = lambda x: (lambda z: z.sub(z.mean(axis=1), axis=0).div(z.std(axis=1), axis=0).fillna(0).to_numpy())(x.rank(axis=1)); c = lambda x: x.sub(x.mean(axis=1), axis=0).fillna(0).to_numpy(); parts.append((r(S), r(Y), c(S), c(Y), S.notna().sum(axis=1).to_numpy()))
    g = np.random.default_rng(1); out = np.zeros((n, 2)); days = sum(len(p[4]) for p in parts)
    for i in range(n):
        fy = ff = yy = 0.
        for a, b, e, f, m in parts:
            j = g.permutation(a.shape[1]); out[i, 0] += ((a * b[:, j]).sum(1) / m).sum(); k = (e != 0) & (f[:, j] != 0); fy += (e * f[:, j]).sum(); ff += (e ** 2 * k).sum(); yy += (f[:, j] ** 2 * k).sum()
        out[i, 1] = fy / (ff * yy) ** .5
    out[:, 0] /= days; return {k: [round(float(np.percentile(out[:, c], q)), 4) for q in (2.5, 50, 97.5)] for c, k in enumerate(("ranks", "money"))}
def one(x): return round(float(err(x.dropna().to_frame(), lambda S, k: np.array([S[:, 0] / k]))[0]), 1)
def sides(T, s, h, n=20):
    d = pd.DataFrame({"day": T.day, "s": s, "raw": T[f"raw {h}"]}).dropna(); g = d.groupby("day").s; d["b"], d["t"] = g.rank(), g.rank(ascending=False); a, z = (d.raw.where(d[k] <= n).groupby(d.day).mean() / h * 1e4 for k in ("t", "b")); m = d.raw.groupby(d.day).mean() / h * 1e4; return {k: {"best 20, bps a day": [round(float(x[v].mean()), 1), one(x[v])] for x in (a,)} | {"worst 20": [round(float(z[v].mean()), 1), one(z[v])], "all": round(float(m[v].mean()), 1)} for k, v in spans(a.index).items()}
def passes(o, h):
    f, r = o["links"], o["need"]; a, z = f["2022-26"], f["2022, 2025, 2026"]; late = [o["one day late"]["2022-26"]] + ([o["one hour late"]["2022-26"]] if h == 1 else [])
    c = {k: {"reaches the line of Sharpe 1, 2022-26": a[k][0] >= r["2022-26"]["link for Sharpe 1"], "pays in 2022, 2025, 2026": z[k][0] >= r["2022, 2025, 2026"]["link to pay"], "over 2.4 errors": a[k][0] > 2.4 * a[k][1], "half left when late": all(l[k][0] >= .5 * a[k][0] > 0 for l in late)} for k in ("ranks", "money")}
    c["paper book"] = {"Sharpe 1 after cost, 2022-26": r["2022-26"]["after"][0] >= 1, "above 0 after cost, 2022, 2025, 2026": r["2022, 2025, 2026"]["after"][0] > 0}; return c | {"PASSES": all(all(v.values()) for v in c.values())}
def main(what):
    T = pd.read_pickle(B.O / "rows.pkl")
    if what == "shuffled":
        J = {}; bad = []
        for sd in (1, 2, 3):
            Z = pd.read_pickle(B.O / f"said_shuffled{sd}.pkl")
            for h in B.HS: J[f"{h} days, seed {sd}"] = x = links(T, Z[h]["said"], h); bad += [(h, sd, k, x["2022-26"][k]) for k in ("ranks", "money") if abs(x["2022-26"][k][0]) > 2 * x["2022-26"][k][1]]
        J["over 2 errors, of 18"] = bad
        for sd in (1, 2, 3):
            f = B.O / f"said_exchanged{sd}.pkl"
            if f.exists(): Z = pd.read_pickle(f); J |= {f"whole coins exchanged, {h} days, seed {sd}": links(T, Z[h]["said"], h) for h in B.HS}
        (H / "read_shuffled.json").write_text(json.dumps(J, indent=1) + "\n"); print(json.dumps({k: (v["2022-26"] if isinstance(v, dict) else v) for k, v in J.items()}, indent=0)); return
    s = json.loads((H / "read_shuffled.json").read_text()); assert len(s["over 2 errors, of 18"]) <= 1, f"the chain taught on nothing says something: {s['over 2 errors, of 18']}"; BK = pd.read_pickle(B.O / "book.pkl")
    Z = pd.read_pickle(B.O / "said_real.pkl"); J = {}
    for h in B.HS:
        x = Z[h]["said"]; b = paper(T, x, h, BK); K = bets(BK, h); W = Z[h]["weights"]; fam = W.groupby(lambda c: c.split(":")[0]).sum(); o = {"links": links(T, x, h), "one day late": links(T, x, h, "late"), "one hour late": links(T, x, h, "hour"), "common move of the outcome rose": links(T, x, h, only=(T[f"common {h}"] > 0).to_numpy()), "fell": links(T, x, h, only=(T[f"common {h}"] < 0).to_numpy()), "separate bets by year": {str(k): round(v, 1) for k, v in K.items()}, "need": need(b, h, K), "coins exchanged at random, 2.5, 50, 97.5 of 100": exchanged(T, x, h), "sides": sides(T, x, h), "weight by family and year": {str(y): fam.loc[:, [c for c in fam if c.year == y]].mean(axis=1).round(3).to_dict() for y in range(2021, 2027)}, "ten heaviest signals": W.mean(axis=1).sort_values(ascending=False).head(10).round(3).to_dict(), "link of ranks and money 2022-26 with a family hidden": {k: [links(T, v, h)["2022-26"][q][0] for q in ("ranks", "money")] for k, v in Z[h]["hidden"].items()}}; o["verdict"] = passes(o, h); J[f"{h} days"] = o
    (H / "read.json").write_text(json.dumps(J, indent=1, default=float) + "\n"); print(json.dumps(J, indent=0, default=float))
if __name__ == "__main__": main(sys.argv[1])

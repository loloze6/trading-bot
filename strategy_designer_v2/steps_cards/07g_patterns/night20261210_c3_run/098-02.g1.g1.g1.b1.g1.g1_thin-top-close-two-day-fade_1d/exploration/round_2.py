import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]; v = b["volume"]
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            rng = (h - l) / c
            df = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "loc": (c - l) / (h - l).replace(0, np.nan),
                "zr1": r1 / sd20,
                "lvr": np.log(v / v.shift(1).rolling(20).mean()),
                "lvr5": np.log(v.rolling(5).mean() / v.shift(5).rolling(20).mean()),
                "lrz": np.log(rng / rng.shift(1).rolling(20).mean()),
                "f2": c.shift(-2) / c - 1,
                "f1": c.shift(-1) / c - 1,
                "f5": c.shift(-5) / c - 1,
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    def prep(h, col):
        g = d[d["pos"] % h == 0].dropna(subset=[col]).copy()
        dr = g.groupby("coin")[col].mean()
        g["u"] = g[col] - g["coin"].map(dr)
        return g[g["rc"]].copy()
    rc2 = prep(2, "f2"); rc1 = prep(1, "f1"); rc5 = prep(5, "f5")
    for x in (rc1, rc2, rc5):
        x["quiet"] = -(x["lvr"] + x["lrz"]) / 2
    def dayt(x, col="u"):
        s = x.groupby("day")[col].sum()
        n = x.groupby("day")[col].count()
        m = x[col].mean()
        dev = (x[col] - m).groupby(x["day"]).sum()
        se = np.sqrt((dev**2).sum()) / len(x)
        return round(m, 5), round(m / se, 2), len(s)
    def qtab(x, col, q=5):
        x = x.dropna(subset=[col]).copy()
        x["q"] = pd.qcut(x[col], q, labels=False, duplicates="drop")
        res = []
        for k, g in x.groupby("q"):
            m, t, nd = dayt(g)
            res.append({"q": k, "n": len(g), "mean_u": m, "t_day": t, "xmid": round(g[col].median(), 3)})
        return pd.DataFrame(res).set_index("q")
    for nm, x in [("h1", rc1), ("h2", rc2), ("h5", rc5)]:
        out[f"{nm} u by quiet"] = qtab(x, "quiet")
        out[f"{nm} u by lvr"] = qtab(x, "lvr")
        out[f"{nm} u by lvr5"] = qtab(x, "lvr5")
    # rank correlation (graded) with day-clustered-ish check
    for nm, x in [("h1", rc1), ("h2", rc2), ("h5", rc5)]:
        y = x.dropna(subset=["quiet", "u"])
        r, p = stats.spearmanr(y["quiet"], y["u"])
        y2 = x.dropna(subset=["lvr5", "u"])
        r2, p2 = stats.spearmanr(y2["lvr5"], y2["u"])
        out[f"{nm} spearman quiet / lvr5"] = f"quiet r {r:.3f} p {p:.3f} n {len(y)}; lvr5 r {r2:.3f} p {p2:.3f}"
    # consistency: top-quiet tercile u2 by year and coin
    y = rc2.dropna(subset=["quiet"]).copy()
    y["top"] = y["quiet"] > y["quiet"].quantile(2/3)
    t = y.groupby(["year", "top"])["u"].agg(["count", "mean"]).unstack().round(4)
    out["h2 quiet top-tercile vs rest by year"] = t
    t = y.groupby(["coin", "top"])["u"].agg(["count", "mean"]).unstack().round(4)
    out["h2 quiet top-tercile vs rest by coin"] = t
    # book: daily return in position vs quiet of entry
    return out

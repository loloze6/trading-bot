import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            f = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b))})
            f["ts"] = pd.to_datetime(b["timestamp"])
            f["reg"] = b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)
            f["z1"] = r1 / sd30
            f["z3"] = c.pct_change(3) / (sd30 * np.sqrt(3))
            f["z10"] = c.pct_change(10) / (sd30 * np.sqrt(10))
            f["z20"] = c.pct_change(20) / (sd30 * np.sqrt(20))
            rng = (b["high"] - b["low"]).astype(float)
            f["clv"] = ((c - b["low"]) / rng.replace(0, np.nan))
            f["wid"] = (rng / c) / sd30
            f["vol"] = b["volume"].astype(float) / b["volume"].astype(float).rolling(20, min_periods=10).mean()
            f["dd20"] = (c / c.rolling(20, min_periods=10).max() - 1) / sd30
            f["volchg"] = sd30 / r1.rolling(90, min_periods=60).std()
            for h in (1, 3, 5, 10):
                f[f"fw{h}"] = c.shift(-h) / c - 1
                f[f"g{h}"] = (f["pos"] % h == 0)
            f["wd"] = f["ts"].dt.weekday
            rows.append(f)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    # drift per coin over all windows (grid)
    for h in (1, 3, 5, 10):
        g = A[A[f"g{h}"]]
        A[f"d{h}"] = A["coin"].map(g.groupby("coin")[f"fw{h}"].mean())
        A[f"x{h}"] = A[f"fw{h}"] - A[f"d{h}"]
    R = A[A["reg"] == "falling agitated"]
    out["regime share"] = A["reg"].value_counts(normalize=True).round(3)
    feats = ["z1", "z3", "z10", "z20", "clv", "wid", "vol", "dd20", "volchg"]
    res = []
    for ft in feats:
        for h in (1, 3, 5, 10):
            g = R[R[f"g{h}"]].dropna(subset=[ft, f"x{h}"])
            g = g.assign(day=g["ts"].dt.floor("D"))
            # day-clustered: average per day
            d = g.groupby("day").agg(x=(f"x{h}", "mean"), v=(ft, "mean"))
            if len(d) < 20: continue
            sl = stats.linregress(d["v"], d["x"])
            res.append({"feat": ft, "h": h, "n_days": len(d), "slope": sl.slope, "t": sl.slope / sl.stderr, "mean_x": d["x"].mean()})
    out["slopes in falling agitated (grid, per day)"] = pd.DataFrame(res).round(4)
    # quintiles of z1 and z3 on h=3,5
    q = []
    for ft in ["z1", "z3", "z10", "dd20", "clv"]:
        for h in (3, 5):
            g = R[R[f"g{h}"]].dropna(subset=[ft, f"x{h}"]).copy()
            g["q"] = pd.qcut(g[ft], 5, labels=False, duplicates="drop")
            s = g.groupby("q")[f"x{h}"].agg(["mean", "count"])
            for k, v in s.iterrows():
                q.append({"feat": ft, "h": h, "q": k, "mean_x": v["mean"], "n": v["count"]})
    out["quintiles"] = pd.DataFrame(q).pivot_table(index=["feat", "h"], columns="q", values="mean_x").round(4)
    # weekday in regime
    g = R[R["g1"]]
    out["weekday x1 in regime"] = g.groupby("wd")["x1"].agg(["mean", "count", lambda s: s.mean() / s.std() * np.sqrt(len(s))]).round(4)
    out["by coin x3 regime"] = R[R["g3"]].groupby("coin")["x3"].agg(["mean", "count"]).round(4)
    return out

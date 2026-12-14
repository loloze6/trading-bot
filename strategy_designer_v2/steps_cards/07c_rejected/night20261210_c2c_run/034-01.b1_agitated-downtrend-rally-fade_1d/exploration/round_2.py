def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 5]
    drift = {}
    for c, ws in bars.items():
        for h in H:
            rs = []
            for w, df in ws.items():
                cl = df["close"].values
                for i in range(0, len(cl) - h, h):
                    rs.append(cl[i + h] / cl[i] - 1)
            drift[(c, h)] = np.mean(rs) if rs else np.nan
    rows = []
    for c, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            cl = df["close"]; hi = df["high"]; lo = df["low"]; op = df["open"]
            r = cl.pct_change()
            sd = r.rolling(30).std()
            z1 = r / sd
            z3 = (cl / cl.shift(3) - 1) / (sd * np.sqrt(3))
            z5 = (cl / cl.shift(5) - 1) / (sd * np.sqrt(5))
            rng = (hi - lo).replace(0, np.nan)
            upwick = (hi - np.maximum(cl, op)) / rng
            ma20 = cl.rolling(20).mean()
            dist20 = (cl / ma20 - 1) / sd
            volz = df["volume"] / df["volume"].rolling(30).mean()
            fa = (df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")
            n = len(df)
            for h in H:
                for i in range(0, n - h, h):
                    if not fa.iloc[i] or np.isnan(sd.iloc[i]):
                        continue
                    fr = cl.iloc[i + h] / cl.iloc[i] - 1
                    rows.append(dict(coin=c, win=w, h=h, z1=z1.iloc[i], z3=z3.iloc[i], z5=z5.iloc[i],
                                     upwick=upwick.iloc[i], dist20=dist20.iloc[i], volz=volz.iloc[i],
                                     ex=fr - drift[(c, h)], tot=fr))
    d = pd.DataFrame(rows)
    out = {}
    def tt(x):
        return x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan
    out["all FA cases: mean excess, total"] = d.groupby("h").agg(n=("ex", "size"), ex=("ex", "mean"), tot=("tot", "mean"), t=("ex", tt))
    sl = []
    for h in H:
        s = d[d.h == h]
        for v in ["z1", "z3", "z5", "upwick", "dist20", "volz"]:
            q = s[[v, "ex"]].dropna()
            res = stats.linregress(q[v], q["ex"])
            sl.append(dict(h=h, var=v, n=len(q), slope=res.slope, t=res.slope / res.stderr))
    out["slope of excess on each measure (all FA)"] = pd.DataFrame(sl)
    s = d[(d.h == 3)].copy()
    for v in ["z3", "dist20", "upwick"]:
        s[v + "q"] = pd.qcut(s[v], 4, labels=False, duplicates="drop")
        g = s.groupby(v + "q")["ex"].agg(["count", "mean", tt])
        g.columns = ["n", "mean_ex", "t"]
        out["h3 quartiles of " + v] = g
    u = d[(d.h == 3) & (d.z1 > 0)].copy()
    u["wq"] = pd.qcut(u["upwick"], 3, labels=False, duplicates="drop")
    out["h3 up days by upper-wick tercile"] = u.groupby("wq")["ex"].agg(["count", "mean", tt])
    s1 = d[d.h == 1].copy()
    s1["d20q"] = pd.qcut(s1["dist20"], 4, labels=False, duplicates="drop")
    out["h1 quartiles of dist20"] = s1.groupby("d20q")["ex"].agg(["count", "mean", tt])
    out["h3 by coin all FA"] = d[d.h == 3].groupby("coin")["ex"].agg(["count", "mean"])
    return out

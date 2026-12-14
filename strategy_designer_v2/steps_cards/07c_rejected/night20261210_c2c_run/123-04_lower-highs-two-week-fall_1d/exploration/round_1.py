def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 7, 14]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        for h in H:
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            hi = df["high"].values; c = df["close"].values; lo = df["low"].values
            n = len(df)
            run = np.zeros(n)
            for i in range(1, n):
                run[i] = run[i - 1] + 1 if hi[i] < hi[i - 1] else 0
            # 7-day return, distance below 14d high
            fa = (df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")
            for i in range(n):
                r = {"coin": coin, "w": w, "pos": i, "run": run[i], "fa": bool(fa.iloc[i]),
                     "day": str(df["timestamp"].iloc[i])[:10], "year": str(df["timestamp"].iloc[i])[:4],
                     "ret7": c[i] / c[i - 7] - 1 if i >= 7 else np.nan,
                     "clv": (c[i] - lo[i]) / (hi[i] - lo[i]) if hi[i] > lo[i] else np.nan}
                for h in H:
                    r[f"x{h}"] = (c[i + h] / c[i] - 1 - drift[(coin, h)]) if i + h < n else np.nan
                rows.append(r)
    d = pd.DataFrame(rows)
    fa = d[d.fa]
    out = {}
    def bucket(x):
        return pd.cut(x, [-0.5, 0.5, 1.5, 2.5, 4.5, 40], labels=["0", "1", "2", "3-4", "5+"])
    tabs = {}
    for h in H:
        g = fa[fa.pos % h == 0].dropna(subset=[f"x{h}"]).copy()
        g["b"] = bucket(g.run)
        t = g.groupby("b", observed=True)[f"x{h}"].agg(["count", "mean"])
        t["t"] = g.groupby("b", observed=True)[f"x{h}"].apply(lambda s: s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan)
        tabs[h] = t
        sl = stats.linregress(g.run, g[f"x{h}"])
        out[f"slope run h{h}"] = f"slope {sl.slope:.5f} t {sl.slope/sl.stderr:.2f} n {len(g)}"
    out["h1 by run"] = tabs[1]; out["h3 by run"] = tabs[3]; out["h7 by run"] = tabs[7]; out["h14 by run"] = tabs[14]
    g = fa[fa.pos % 14 == 0].dropna(subset=["x14"]).copy()
    g["inrun"] = g.run >= 1
    out["h14 run>=1 by coin"] = g.groupby(["coin", "inrun"])["x14"].agg(["count", "mean"]).unstack()
    out["h14 run>=1 by year"] = g.groupby(["year", "inrun"])["x14"].agg(["count", "mean"]).unstack()
    # 7-day return quintiles in fa, h7 and h14
    for h in [7, 14]:
        gg = fa[fa.pos % h == 0].dropna(subset=[f"x{h}", "ret7"]).copy()
        gg["q"] = pd.qcut(gg.ret7, 5, labels=False)
        out[f"h{h} by ret7 quintile"] = gg.groupby("q")[[f"x{h}", "ret7"]].agg(["count", "mean"])
    # clv in runs
    gg = fa[(fa.pos % 7 == 0) & (fa.run >= 2)].dropna(subset=["x7", "clv"]).copy()
    gg["q"] = pd.qcut(gg.clv, 3, labels=False)
    out["h7 runs>=2 by close location"] = gg.groupby("q")["x7"].agg(["count", "mean"])
    out["fa share of bars"] = float(d.fa.mean())
    return out

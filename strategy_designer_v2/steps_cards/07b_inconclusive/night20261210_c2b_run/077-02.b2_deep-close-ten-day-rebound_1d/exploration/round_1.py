def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    hs = [1, 3, 5, 10, 20]
    coin_mean = {}
    for coin, ws in bars.items():
        for h in hs:
            rets = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rets.append(c[i + h] / c[i] - 1)
            coin_mean[(coin, h)] = np.mean(rets) if rets else np.nan
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            n = len(df)
            for i in range(0, n, 10):
                if not (df.loc[i, "regime_trend"] == "falling" and df.loc[i, "regime_agitation"] == "agitated"):
                    continue
                f = df.loc[i, "forecast"]
                if not (f > 0):
                    continue
                r = {"coin": coin, "w": w, "year": pd.Timestamp(df.loc[i, "timestamp"]).year,
                     "f": f, "day": i}
                for h in hs:
                    r[f"x{h}"] = (c[i + h] / c[i] - 1 - coin_mean[(coin, h)]) if i + h < n else np.nan
                    r[f"t{h}"] = (c[i + h] / c[i] - 1) if i + h < n else np.nan
                # prior 20-day return
                r["past20"] = c[i] / c[i - 20] - 1 if i >= 20 else np.nan
                rows.append(r)
    d = pd.DataFrame(rows)
    out = {}
    def slope(sub, col):
        s = sub.dropna(subset=[col])
        if len(s) < 8:
            return (len(s), np.nan, np.nan)
        res = stats.linregress(s["f"], s[col])
        return (len(s), res.slope, res.slope / res.stderr if res.stderr > 0 else np.nan)
    hz = []
    for h in hs:
        n, sl, t = slope(d, f"x{h}")
        s = d[f"x{h}"].dropna()
        hz.append({"h": h, "n": n, "slope": sl, "t": t, "mean_x": s.mean(), "t_mean": s.mean() / (s.std() / np.sqrt(len(s))), "mean_total": d[f"t{h}"].mean()})
    out["by_horizon"] = pd.DataFrame(hz)
    d["terc"] = pd.qcut(d["f"].rank(method="first"), 3, labels=["low", "mid", "high"])
    g = d.groupby("terc")[["f", "x1", "x5", "x10", "x20"]].agg(["mean", "count"])
    out["by_tercile"] = g
    cc = []
    for coin, s in d.groupby("coin"):
        n, sl, t = slope(s, "x10")
        cc.append({"coin": coin, "n": n, "slope": sl, "t": t, "mean_x10": s["x10"].mean()})
    out["by_coin"] = pd.DataFrame(cc)
    yy = []
    for y, s in d.groupby("year"):
        n, sl, t = slope(s, "x10")
        yy.append({"year": y, "n": n, "slope": sl, "t": t, "mean_x10": s["x10"].mean()})
    out["by_year"] = pd.DataFrame(yy)
    d["pastq"] = pd.qcut(d["past20"].rank(method="first"), 3, labels=["deepfall", "mid", "mild"])
    out["by_past20"] = d.groupby("pastq")[["past20", "f", "x10"]].agg(["mean", "count"])
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 5, 10]
    # drift per coin per horizon on non-overlapping grids over all windows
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
            cl = df["close"]
            r = cl.pct_change()
            sd = r.rolling(30).std()
            z = r / sd
            fa = (df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")
            rng = (df["high"] - df["low"]).replace(0, np.nan)
            clv = (df["close"] - df["low"]) / rng
            n = len(df)
            for h in H:
                for i in range(0, n - h, h):
                    if not fa.iloc[i] or np.isnan(z.iloc[i]):
                        continue
                    fr = cl.iloc[i + h] / cl.iloc[i] - 1
                    rows.append(dict(coin=c, win=w, h=h, z=z.iloc[i], ex=fr - drift[(c, h)],
                                     tot=fr, clv=clv.iloc[i], year=pd.Timestamp(df["timestamp"].iloc[i]).year))
    d = pd.DataFrame(rows)
    out = {}
    d["zbin"] = pd.cut(d["z"], [-99, -2, -1, -0.3, 0.3, 1, 2, 99])
    g = d.groupby(["h", "zbin"])["ex"].agg(["count", "mean", lambda x: x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan])
    g.columns = ["n", "mean_ex", "t"]
    out["excess by horizon and z-bin (FA)"] = g.reset_index()
    sl = []
    for h in H:
        s = d[(d.h == h) & (d.z > 0)]
        res = stats.linregress(s["z"], s["ex"])
        s2 = d[d.h == h]
        res2 = stats.linregress(s2["z"], s2["ex"])
        sl.append(dict(h=h, n_up=len(s), slope_up=res.slope, t_up=res.slope / res.stderr,
                       n_all=len(s2), slope_all=res2.slope, t_all=res2.slope / res2.stderr))
    out["slope of excess on z"] = pd.DataFrame(sl)
    u = d[(d.h == 3) & (d.z > 0)]
    out["h3 up days by coin"] = u.groupby("coin")["ex"].agg(["count", "mean"])
    out["h3 up days by year"] = u.groupby("year")["ex"].agg(["count", "mean"])
    u2 = d[(d.h == 3) & (d.z > 1)].copy()
    u2["clvbin"] = pd.cut(u2["clv"], [0, 0.5, 0.8, 1.01])
    out["h3 z>1 by close location"] = u2.groupby("clvbin")["ex"].agg(["count", "mean"])
    dn = d[(d.h == 3) & (d.z < -1)].copy()
    dn["clvbin"] = pd.cut(dn["clv"], [-0.01, 0.2, 0.5, 1.01])
    out["h3 z<-1 by close location"] = dn.groupby("clvbin")["ex"].agg(["count", "mean"])
    return out

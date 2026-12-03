def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    recs = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = df["close"].astype(float).values
            r = pd.Series(c).pct_change()
            sd = r.rolling(30, min_periods=20).std()
            z = (r / sd.shift(1)).values
            rc = ((df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")).values
            yr = pd.to_datetime(df["timestamp"]).dt.year.values
            n = len(df)
            for i in range(n):
                d = dict(coin=coin, w=w, i=i, year=yr[i], z=z[i], rc=rc[i])
                for k in (3, 5):
                    d[f"reb{k}"] = c[i+k]/c[i]-1 if i+k < n else np.nan
                    for h in (10, 15, 20):
                        d[f"g{k}_{h}"] = c[i+k+h]/c[i+k]-1 if i+k+h < n else np.nan
                for h in (3, 5, 10, 20):
                    d[f"f{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                recs.append(d)
    D = pd.DataFrame(recs)
    out = {}
    drift = {}
    for h in (3, 5, 10, 15, 20):
        D[f"F{h}"] = pd.concat([pd.DataFrame({"coin": bars_coin, "v": np.nan}) for bars_coin in []] or [pd.Series(dtype=float)]) if False else np.nan
    # drift per coin per horizon from non-overlapping grid of close-to-close
    for coin, ws in bars.items():
        for h in (3, 5, 10, 15, 20):
            vals = []
            for w, df in ws.items():
                c = df.sort_values("timestamp")["close"].astype(float).values
                for j in range(0, len(c)-h, h):
                    vals.append(c[j+h]/c[j]-1)
            drift[(coin, h)] = np.mean(vals) if vals else np.nan
    def dclu(x, days):
        s = pd.Series(x.values, index=days.values).groupby(level=0).sum()
        Dn = len(s); 
        if Dn < 3: return np.nan, Dn
        m = x.sum()/len(x)
        dev = pd.Series((x - x.mean()).values, index=days.values).groupby(level=0).sum()
        se = np.sqrt((dev**2).sum() * Dn/(Dn-1)) / len(x)
        return m/se, Dn
    rows = []
    E0 = D[D["rc"] & (D["z"] < 0)].copy()
    for k in (3, 5):
        for h in (10, 15, 20):
            col = f"g{k}_{h}"
            E = E0.dropna(subset=[col]).copy()
            E["cell"] = E["i"] // 20
            E = E.loc[E.groupby(["coin", "w", "cell"])["z"].idxmin()]
            E["u"] = -(E[col] - E["coin"].map(lambda cc: drift[(cc, h)]))
            for lab, sub in [("all falls", E), ("z<-1", E[E.z < -1]), ("z<-2", E[E.z < -2])]:
                t, nd = dclu(sub["u"], sub["coin"] + sub["w"] + sub["i"].astype(str))
                rows.append(dict(start=k, h=h, grp=lab, n=len(sub), short_unusual=sub["u"].mean(), t=t))
            if len(E) > 5:
                sl = stats.linregress(-E["z"], E["u"])
                rows.append(dict(start=k, h=h, grp="slope on |z|", n=len(E), short_unusual=sl.slope, t=sl.slope/sl.stderr))
            # condition on rebound in first k days
            E["rebounded"] = E[f"reb{k}"] > 0
            for lab, sub in E.groupby("rebounded"):
                rows.append(dict(start=k, h=h, grp=f"rebound {lab}", n=len(sub), short_unusual=sub["u"].mean(),
                                 t=sub["u"].mean()/(sub["u"].std()/np.sqrt(len(sub))) if len(sub) > 2 else np.nan))
    out["delayed start"] = pd.DataFrame(rows).round(4)
    # rebound size after falls by z bucket (3 days), grid 3
    E = D[D["rc"] & (D["z"] < 0)].dropna(subset=["f3", "z"]).copy()
    E["cell"] = E["i"] // 3
    E = E.loc[E.groupby(["coin", "w", "cell"])["z"].idxmin()]
    E["u3"] = E["f3"] - E["coin"].map(lambda cc: drift[(cc, 3)])
    E["zb"] = pd.cut(E["z"], [-99, -2, -1.5, -1, -0.5, 0])
    out["3d unusual move after fall by z bucket"] = E.groupby("zb")["u3"].agg(["count", "mean"]).round(4)
    out["3d unusual by coin"] = E.groupby("coin")["u3"].agg(["count", "mean"]).round(4)
    out["3d unusual by year"] = E.groupby("year")["u3"].agg(["count", "mean"]).round(4)
    # all rc grid bars 3d unusual (baseline)
    B = D[D["rc"] & (D["i"] % 3 == 0)].dropna(subset=["f3"]).copy()
    B["u3"] = B["f3"] - B["coin"].map(lambda cc: drift[(cc, 3)])
    B["down"] = B["z"] < 0
    out["rc 3d unusual by down day"] = B.groupby("down")["u3"].agg(["count", "mean"]).round(4)
    return out

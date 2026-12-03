def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = df["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=20).std()
            z = r / sd.shift(1)
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            yr = pd.to_datetime(df["timestamp"]).dt.year
            for i in range(len(df)):
                rows.append((coin, w, i, yr.iloc[i], z.iloc[i], r.iloc[i], bool(rc.iloc[i]),
                             {h: (c.iloc[i+h]/c.iloc[i]-1) if i+h < len(df) else np.nan for h in (1,3,5,10,20)}))
    out = {}
    recs = []
    for coin, w, i, y, z, r, rc, fw in rows:
        d = dict(coin=coin, w=w, i=i, year=y, z=z, r=r, rc=rc)
        for h, v in fw.items(): d[f"f{h}"] = v
        recs.append(d)
    D = pd.DataFrame(recs)
    out["rc share of bars"] = D["rc"].mean()
    summ = []
    for h in (1, 3, 5, 10, 20):
        g = D[D["i"] % h == 0].dropna(subset=[f"f{h}"])
        drift = g.groupby("coin")[f"f{h}"].mean()
        usual = g.groupby("coin")[f"f{h}"].std()
        D[f"u{h}"] = D[f"f{h}"] - D["coin"].map(drift)
        D[f"s{h}"] = D[f"u{h}"] / D["coin"].map(usual)
        # cases: in each cell, the largest fall in rising calm
        E = D[D["rc"] & (D["z"] < 0)].dropna(subset=[f"u{h}", "z"]).copy()
        E["cell"] = E["i"] // h
        E = E.loc[E.groupby(["coin", "w", "cell"])["z"].idxmin()]
        for lab, sub in [("all falls", E), ("z<-1", E[E.z < -1]), ("z<-2", E[E.z < -2]), ("z>=-1", E[E.z >= -1])]:
            x = -sub[f"u{h}"]  # short side
            t = x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan
            summ.append(dict(h=h, grp=lab, n=len(x), mean_short_unusual=x.mean(), t=t,
                             mean_short_total=-sub[f"f{h}"].mean(), strength=-sub[f"s{h}"].mean()))
        if len(E) > 5:
            sl = stats.linregress(-E["z"], -E[f"u{h}"])
            summ.append(dict(h=h, grp="slope short-unusual on |z|", n=len(E), mean_short_unusual=sl.slope, t=sl.slope/sl.stderr))
        # baseline rising calm grid bars
        B = D[D["rc"] & (D["i"] % h == 0)].dropna(subset=[f"u{h}"])
        x = -B[f"u{h}"]
        summ.append(dict(h=h, grp="rc grid baseline", n=len(x), mean_short_unusual=x.mean(), t=x.mean()/(x.std()/np.sqrt(len(x)))))
    out["by horizon"] = pd.DataFrame(summ).round(4)
    E = D[D["rc"] & (D["z"] < -1)].dropna(subset=["u20"]).copy()
    E["cell"] = E["i"] // 20
    E = E.loc[E.groupby(["coin", "w", "cell"])["z"].idxmin()]
    out["z<-1 h20 by coin"] = E.groupby("coin")["u20"].agg(["count", "mean"]).round(4)
    out["z<-1 h20 by year"] = E.groupby("year")["u20"].agg(["count", "mean"]).round(4)
    out["z<-1 h20 by window"] = E.groupby("w")["u20"].agg(["count", "mean"]).round(4)
    E5 = D[D["rc"] & (D["z"] < -1)].dropna(subset=["u5"]).copy()
    E5["cell"] = E5["i"] // 5
    E5 = E5.loc[E5.groupby(["coin", "w", "cell"])["z"].idxmin()]
    out["z<-1 h5 by coin"] = E5.groupby("coin")["u5"].agg(["count", "mean"]).round(4)
    # rc baseline drift vs all-window drift for h20
    B = D[D["i"] % 20 == 0].dropna(subset=["f20"])
    out["h20 mean return rc vs not"] = B.groupby("rc")["f20"].agg(["count", "mean"]).round(4)
    return out

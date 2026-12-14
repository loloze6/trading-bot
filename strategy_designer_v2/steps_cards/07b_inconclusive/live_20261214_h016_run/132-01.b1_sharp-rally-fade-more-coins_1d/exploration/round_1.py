def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 5, 10]
    rows = []
    allret = {h: {} for h in H}
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float).values
            v = df["volume"].astype(float).values
            n = len(c)
            r = pd.Series(c).pct_change()
            sd = r.rolling(20).std()
            sc = (r / sd).values
            vol = pd.Series(v)
            vr = (vol / vol.shift(1).rolling(20).mean()).values
            tr = df["regime_trend"].values; ag = df["regime_agitation"].values
            for h in H:
                idx = np.arange(0, n - h, h)
                allret[h].setdefault(coin, []).extend(list(c[idx + h] / c[idx] - 1))
            for t in range(n):
                rows.append(dict(coin=coin, w=w, t=t, n=n, sc=sc[t], vr=vr[t],
                                 ca=(tr[t] == "choppy") and (ag[t] == "agitated"),
                                 tr=tr[t], ag=ag[t],
                                 day=str(df["timestamp"].iloc[t])[:10],
                                 **{f"f{h}": (c[t+h]/c[t]-1) if t+h < n else np.nan for h in H}))
    d = pd.DataFrame(rows)
    drift = {h: {k: np.mean(v) for k, v in allret[h].items()} for h in H}
    for h in H:
        d[f"u{h}"] = -(d[f"f{h}"] - d["coin"].map(drift[h]))  # short-direction unusual
    def summ(s, h, grid=True):
        s = s[s[f"u{h}"].notna()]
        if grid:
            s = s[s["t"] % h == 0]
        if len(s) < 3:
            return pd.Series(dict(n=len(s), mean=np.nan, t=np.nan, days=0))
        g = s.groupby("day")[f"u{h}"].agg(["sum", "count"])
        m = g["sum"].sum() / g["count"].sum()
        dev = s[f"u{h}"] - m
        gd = dev.groupby(s["day"]).sum()
        se = np.sqrt((gd**2).sum()) / g["count"].sum()
        return pd.Series(dict(n=len(s), mean=m, t=m/se if se > 0 else np.nan, days=len(g)))
    out = {}
    ca = d[d["ca"]]
    # horizons, threshold 2
    out["ca sc>=2 by horizon"] = pd.DataFrame({h: summ(ca[ca.sc >= 2], h) for h in H}).T
    # all-bars (not gridded) to see more cases
    out["ca sc>=2 by horizon, every bar"] = pd.DataFrame({h: summ(ca[ca.sc >= 2], h, grid=False) for h in H}).T
    # by scaled bucket, h=3, every bar
    ca2 = ca.copy()
    ca2["b"] = pd.cut(ca2.sc, [-np.inf, 0, 1, 1.5, 2, 3, np.inf])
    out["ca by sc bucket h3 everybar"] = ca2.groupby("b").apply(lambda s: summ(s, 3, False))
    out["ca by sc bucket h5 everybar"] = ca2.groupby("b").apply(lambda s: summ(s, 5, False))
    # volume split among sc>=1.5
    s = ca[ca.sc >= 1.5].copy()
    s["vq"] = pd.qcut(s.vr, 3, labels=["lowvol", "mid", "high"])
    out["ca sc>=1.5 by volume tercile h3"] = s.groupby("vq").apply(lambda x: summ(x, 3, False))
    out["ca sc>=1.5 by volume tercile h5"] = s.groupby("vq").apply(lambda x: summ(x, 5, False))
    out["ca sc>=1.5 vol ratio median"] = float(s.vr.median())
    # by coin and window h3, sc>=2 every bar
    s2 = ca[ca.sc >= 2]
    out["ca sc>=2 by coin h3"] = s2.groupby("coin").apply(lambda x: summ(x, 3, False))
    out["ca sc>=2 by window h3"] = s2.groupby("w").apply(lambda x: summ(x, 3, False))
    # other regimes for contrast
    d["reg"] = d.tr + "_" + d.ag
    out["sc>=2 all regimes h3 everybar"] = d[d.sc >= 2].groupby("reg").apply(lambda x: summ(x, 3, False))
    return out

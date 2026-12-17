def explore(data):
    import numpy as np, pandas as pd
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            s = pd.Series(c)
            r1 = s.pct_change()
            ret20 = s.pct_change(20).values
            vol20 = r1.rolling(20).std().values
            vol60 = r1.rolling(60, min_periods=40).std().values
            high90 = pd.Series(b["high"].values).shift(1).rolling(90, min_periods=30).max().values
            low90 = pd.Series(b["low"].values).shift(1).rolling(90, min_periods=30).min().values
            pos90 = (c - low90) / (high90 - low90)
            for i in range(0, n - H, H):
                rows.append(dict(coin=coin, w=w, wn=int(w[1:]), i=i,
                                 day=pd.Timestamp(b["timestamp"].iloc[i]).normalize(),
                                 yr=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                 fwd=c[i + H] / c[i] - 1,
                                 trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                 ret20=ret20[i], dhigh=c[i] / high90[i] - 1, pos90=pos90[i],
                                 vr=vol20[i] / vol60[i] if vol60[i] == vol60[i] else np.nan,
                                 vol20=vol20[i]))
    g = pd.DataFrame(rows)
    sd = g.groupby("coin")["fwd"].std()
    g["ex"] = g["fwd"] - g["coin"].map(g.groupby("coin")["fwd"].mean())
    g["z"] = g["ex"] / g["coin"].map(sd)
    out = {}

    def dayt(df, col="ex"):
        d = df.groupby("day")[col].sum()
        n = len(df); m = df[col].mean()
        se = np.sqrt(((df.groupby("day")[col].apply(lambda x: (x - m).sum())) ** 2).sum()) / n
        return pd.Series(dict(n=n, days=d.size, mean=m, t=m / se if se > 0 else np.nan))

    def corr_t(df, x, y="z"):
        df = df.dropna(subset=[x, y])
        r = df[[x, y]].corr().iloc[0, 1]; n = len(df)
        return pd.Series(dict(n=n, r=r, t=r * np.sqrt((n - 2) / (1 - r * r))))

    calm = g[g.agit == "calm"].copy()
    ag = g[g.agit == "agitated"].copy()
    # graded: in calm, ret20 and pos90 vs forward excess (strength z)
    tab = {}
    for nm, df in [("calm", calm), ("agitated", ag)]:
        for x in ["ret20", "pos90", "dhigh", "vr", "vol20"]:
            tab[(nm, x)] = corr_t(df, x)
    out["graded correlations with fwd z"] = pd.DataFrame(tab).T.round(3)
    tab = {}
    for tr in ["rising", "choppy", "falling"]:
        for x in ["ret20", "pos90"]:
            tab[(tr, x)] = corr_t(calm[calm.trend == tr], x)
        tab[(tr, "vr_agit")] = corr_t(ag[ag.trend == tr], "vr")
    out["calm graded by trend (vr row: agitated)"] = pd.DataFrame(tab).T.round(3)
    # calm pos90 terciles with day-clustered t, by trend
    calm["p3"] = pd.qcut(calm["pos90"], 3, labels=["low", "mid", "high"])
    out["calm pos90 tercile dayt"] = calm.dropna(subset=["p3"]).groupby("p3").apply(dayt).round(4)
    out["calm pos90 tercile x trend dayt"] = calm.dropna(subset=["p3"]).groupby(["trend", "p3"]).apply(dayt).round(4)
    # stability across window halves and years
    calm["half"] = np.where(calm.wn <= 11, "w1-11", "w12-18")
    out["calm ret20 corr by half"] = calm.groupby("half").apply(lambda d: corr_t(d, "ret20")).round(3)
    out["calm pos90 corr by half"] = calm.groupby("half").apply(lambda d: corr_t(d, "pos90")).round(3)
    out["calm pos90 corr by coin"] = calm.groupby("coin").apply(lambda d: corr_t(d, "pos90")).round(3)
    ag["vr3"] = pd.qcut(ag["vr"], 3, labels=["low", "mid", "high"])
    out["agit vr tercile dayt"] = ag.dropna(subset=["vr3"]).groupby("vr3").apply(dayt).round(4)
    ag["half"] = np.where(ag.wn <= 11, "w1-11", "w12-18")
    out["agit vr corr by half"] = ag.groupby("half").apply(lambda d: corr_t(d, "vr")).round(3)
    out["agit vr corr by coin"] = ag.groupby("coin").apply(lambda d: corr_t(d, "vr")).round(3)
    return out

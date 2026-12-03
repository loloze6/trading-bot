def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    drift = {}
    for coin, wins in bars.items():
        for H in (10, 20):
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - H, H)
                allr += list(c[idx + H] / c[idx] - 1)
            drift[(coin, H)] = (np.mean(allr), np.std(allr, ddof=1))
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            vol = r.rolling(30).std()
            vol90 = r.rolling(90).std()
            vratio = vol / vol90
            vmed = vol.rolling(180, min_periods=60).median()
            vrel = vol / vmed
            hi20 = c / c.rolling(20).max() - 1
            hi20v = hi20 / (vol * np.sqrt(20))
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            ts = pd.to_datetime(b["timestamp"])
            n = len(b)
            for H in (10, 20):
                d, s = drift[(coin, H)]
                for i in range(0, n - H, H):
                    if not rc.iloc[i]:
                        continue
                    f = c.iloc[i + H] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, H=H, day=ts.iloc[i].normalize(), year=ts.iloc[i].year,
                                     vol=vol.iloc[i], vratio=vratio.iloc[i], vrel=vrel.iloc[i],
                                     hi20=hi20.iloc[i], hi20v=hi20v.iloc[i],
                                     su=-(f - d), st=-f, strength=-(f - d) / s))
    df = pd.DataFrame(rows)
    # within-coin demeaned vol
    df["vol_dm"] = df["vol"] - df.groupby(["coin", "H"])["vol"].transform("mean")
    df["lvol_dm"] = np.log(df["vol"]) - df.groupby(["coin", "H"])["vol"].transform(lambda x: np.log(x).mean())
    out = {}
    res = []
    for H in (10, 20):
        g = df[df.H == H]
        for f in ["vol", "vol_dm", "lvol_dm", "vratio", "vrel", "hi20", "hi20v"]:
            gg = g[[f, "su"]].dropna()
            if len(gg) < 10: continue
            sl = stats.linregress(gg[f], gg["su"])
            res.append(dict(H=H, feat=f, n=len(gg), slope=sl.slope, t=sl.slope / sl.stderr))
    out["slopes"] = pd.DataFrame(res)
    # vol per coin slopes at H10
    pc = []
    for coin, g in df[df.H == 10].groupby("coin"):
        gg = g[["vol", "su"]].dropna()
        if len(gg) >= 6:
            sl = stats.linregress(gg["vol"], gg["su"])
            pc.append(dict(coin=coin, n=len(gg), slope=sl.slope, t=sl.slope / sl.stderr))
    out["H10 vol slope per coin"] = pd.DataFrame(pc)
    for H in (10, 20):
        g = df[df.H == H].dropna(subset=["lvol_dm"]).copy()
        g["q"] = pd.qcut(g["lvol_dm"], 3, labels=False)
        out[f"H{H} terciles within-coin log vol"] = g.groupby("q").agg(m_unusual=("su", "mean"), m_total=("st", "mean"),
                                                                     strength=("strength", "mean"), n=("su", "count"))
        g2 = df[df.H == H].dropna(subset=["vrel"]).copy()
        g2["q"] = pd.qcut(g2["vrel"], 3, labels=False)
        out[f"H{H} terciles vrel (vol / own 180d median)"] = g2.groupby("q").agg(lo=("vrel", "min"), hi=("vrel", "max"),
                                                                              m_unusual=("su", "mean"), m_total=("st", "mean"), n=("su", "count"))
    # top within-coin vol tercile, short unusual by year and by window halves, t clustered by day
    g = df[df.H == 10].dropna(subset=["lvol_dm"]).copy()
    g["q"] = pd.qcut(g["lvol_dm"], 3, labels=False)
    top = g[g.q == 2]
    out["H10 top tercile by year"] = top.groupby("year")["su"].agg(["mean", "count"])
    dsum = top.groupby("day")["su"].sum()
    out["H10 top tercile t by day"] = pd.Series({"mean": top["su"].mean(), "t_days": dsum.mean() / (dsum.std(ddof=1) / np.sqrt(len(dsum))) , "days": len(dsum)})
    wnum = g["w"].str[1:].astype(int)
    g["half"] = np.where(wnum <= 12, "w1-w12", "w13-w18")
    out["H10 within-coin vol slope by half"] = pd.DataFrame([dict(half=h, n=len(x), slope=stats.linregress(x["lvol_dm"], x["su"]).slope,
                                                                  t=stats.linregress(x["lvol_dm"], x["su"]).slope / stats.linregress(x["lvol_dm"], x["su"]).stderr)
                                                             for h, x in g.groupby("half")])
    return out

def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    for coin, ws in bars.items():
        allr = []
        for w, df in ws.items():
            c = df["close"].values
            idx = np.arange(0, len(c) - 10, 10)
            allr += list(c[idx + 10] / c[idx] - 1)
        m10 = np.mean(allr) if allr else np.nan
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            lr = np.log(c).diff()
            r30 = c / c.shift(30) - 1
            vol30 = lr.rolling(30).std() * np.sqrt(30)
            vol90 = lr.rolling(90).std() * np.sqrt(30)
            z = (r30 - r30.rolling(60, min_periods=20).mean()) / r30.rolling(60, min_periods=20).std()
            r60 = c / c.shift(60) - 1
            n = len(df)
            for i in range(n - 10):
                rows.append(dict(coin=coin, win=w, i=i, off=i % 10, ts=df["timestamp"].iloc[i],
                                 trend=df["regime_trend"].iloc[i], agit=df["regime_agitation"].iloc[i],
                                 r30=r30.iloc[i], z=z.iloc[i], fc=df["forecast"].iloc[i],
                                 rv30=r30.iloc[i] / vol30.iloc[i] if vol30.iloc[i] > 0 else np.nan,
                                 rv90=r30.iloc[i] / vol90.iloc[i] if vol90.iloc[i] > 0 else np.nan,
                                 r60=r60.iloc[i],
                                 f10=c.iloc[i + 10] / c.iloc[i] - 1 - m10,
                                 tot10=c.iloc[i + 10] / c.iloc[i] - 1))
    g = pd.DataFrame(rows)
    cc = g[(g.trend == "choppy") & (g.agit == "calm")].copy()
    fa = cc[cc.r30 < 0].copy()
    # per grid offset: correlations of grading measures with f10 on fall cases
    res = []
    for off in range(10):
        d = fa[fa.off == off]
        row = {"off": off, "n": len(d)}
        for col in ("r30", "z", "rv30", "rv90", "fc", "r60"):
            dd = d[[col, "f10"]].dropna()
            row[col] = stats.pearsonr(dd[col], dd["f10"])[0] if len(dd) > 4 else np.nan
        row["meanf10%"] = 100 * d["f10"].mean()
        row["meantot%"] = 100 * d["tot10"].mean()
        res.append(row)
    out["fall cases per grid offset: corr(measure, f10)"] = pd.DataFrame(res).set_index("off").round(3)
    # offset-0 grid fall cases: correlation of r30 with z
    d0 = fa[fa.off == 0]
    out["offset0 corr r30 vs z, r30 vs fc"] = f"{d0[['r30','z']].corr().iloc[0,1]:.3f}, {d0[['r30','fc']].dropna().corr().iloc[0,1]:.3f}"
    # all offsets pooled (overlapping, info only): quintile of r30 among falls
    fa["q"] = pd.qcut(fa["r30"], 4, labels=False, duplicates="drop")
    out["falls (all offsets, overlapping) r30 quartiles"] = fa.groupby("q").agg(r30=("r30", "mean"), z=("z", "mean"), n=("f10", "count"), f10=("f10", "mean"), tot10=("tot10", "mean"))
    fa["qz"] = pd.qcut(fa["z"], 4, labels=False, duplicates="drop")
    out["falls (all offsets) z quartiles"] = fa.groupby("qz").agg(z=("z", "mean"), r30=("r30", "mean"), n=("f10", "count"), f10=("f10", "mean"))
    fa["qv"] = pd.qcut(fa["rv90"], 4, labels=False, duplicates="drop")
    out["falls (all offsets) rv90 quartiles"] = fa.groupby("qv").agg(rv90=("rv90", "mean"), n=("f10", "count"), f10=("f10", "mean"))
    out["falls by coin (offset0)"] = d0.groupby("coin").agg(n=("f10", "count"), f10=("f10", "mean"), tot=("tot10", "mean"))
    out["falls by window (offset0)"] = d0.groupby("win").agg(n=("f10", "count"), f10=("f10", "mean"), r30=("r30", "mean"))
    out["cc share of days by window"] = cc.groupby("win").size()
    return out

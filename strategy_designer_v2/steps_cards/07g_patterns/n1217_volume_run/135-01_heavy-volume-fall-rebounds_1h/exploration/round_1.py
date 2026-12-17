def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 48
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            v = b["volume"].astype(float).values
            n = len(b)
            if n < 800:
                continue
            ret24 = pd.Series(c).pct_change(24)
            absm = ret24.abs().rolling(720, min_periods=300).mean()
            vol24 = pd.Series(v).rolling(24).mean()
            volbase = pd.Series(v).shift(24).rolling(720, min_periods=300).mean()
            hv = pd.Series(c).pct_change().rolling(720, min_periods=300).std()
            ts = pd.to_datetime(b["timestamp"])
            fc = b["forecast"].astype(float).values
            for i in range(0, n - H, H):
                rows.append(dict(coin=coin, w=w, fwd=c[i + H] / c[i] - 1,
                                 r24=ret24.iloc[i], sz=ret24.iloc[i] / absm.iloc[i] if absm.iloc[i] else np.nan,
                                 vr=vol24.iloc[i] / volbase.iloc[i] if volbase.iloc[i] else np.nan,
                                 hv=hv.iloc[i], fc=fc[i],
                                 tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                 day=ts.iloc[i].floor("D"), wd=ts.iloc[i].weekday(), hr=ts.iloc[i].hour,
                                 yr=ts.iloc[i].year))
    df = pd.DataFrame(rows)
    df["drift"] = df.groupby("coin")["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    df["reg"] = df["tr"] + " " + df["ag"]

    def summ(g):
        dsum = g.groupby("day")["ex"].sum()
        t = g["ex"].mean() / (dsum.std(ddof=1) * np.sqrt(len(dsum)) / len(g)) if len(dsum) > 2 else np.nan
        return pd.Series({"n": len(g), "days": len(dsum), "mean_ex%": 100 * g["ex"].mean(),
                          "mean_fwd%": 100 * g["fwd"].mean(), "t_day": t})

    out = {}
    out["all grid"] = summ(df)
    fall = df[df["fc"] > 0].copy()
    out["forecast>0"] = summ(fall)
    fall["fq"] = pd.qcut(fall["fc"], 5, labels=False, duplicates="drop")
    out["by forecast quintile"] = fall.groupby("fq").apply(summ)
    d = df.dropna(subset=["sz", "vr"]).copy()
    d["szq"] = pd.qcut(d["sz"], 5, labels=False)
    d["vrq"] = pd.qcut(d["vr"], 3, labels=False)
    out["mean ex% by size quint (rows) x vol tercile"] = d.pivot_table(index="szq", columns="vrq", values="ex", aggfunc="mean") * 100
    out["n by size x vol"] = d.pivot_table(index="szq", columns="vrq", values="ex", aggfunc="count")
    out["by 24h size quintile all"] = d.groupby("szq").apply(summ)
    out["falls by regime"] = fall.groupby("reg").apply(summ)
    out["all bars by regime"] = df.groupby("reg").apply(summ)
    d["hvq"] = pd.qcut(d["hv"], 3, labels=False)
    out["ex% size quint x hourly-vol tercile"] = d.pivot_table(index="szq", columns="hvq", values="ex", aggfunc="mean") * 100
    out["falls by weekday"] = fall.groupby("wd").apply(summ)
    out["all by weekday"] = df.groupby("wd").apply(summ)
    out["falls by year"] = fall.groupby("yr").apply(summ)
    return out

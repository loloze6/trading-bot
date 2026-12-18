def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            cols = ["close"] + [f"other_close_{k}" for k in range(1, 12) if f"other_close_{k}" in b.columns]
            C = b[cols].apply(pd.to_numeric, errors="coerce")
            L = np.log(C)
            r3 = L - L.shift(3)
            mkt = r3.mean(axis=1, skipna=True)
            n = r3.notna().sum(axis=1)
            breadth = ((r3 > 0).sum(axis=1) - (r3 < 0).sum(axis=1)) / n.replace(0, np.nan)
            sd3 = mkt.rolling(60, min_periods=20).std()
            gap = r3["close"] - mkt
            c = b["close"].astype(float)
            for h in [5, 10]:
                fwd = c.shift(-h) / c - 1
                Lf = L.shift(-h) - L
                mfwd = Lf.mean(axis=1, skipna=True)
                for i in range(0, len(b), h):
                    if np.isnan(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, day=str(b["timestamp"].iloc[i])[:10],
                                     fwd=fwd.iloc[i], mfwd=mfwd.iloc[i], rel=Lf["close"].iloc[i] - mfwd.iloc[i],
                                     mkt=mkt.iloc[i], br=breadth.iloc[i], gap=gap.iloc[i],
                                     mz=mkt.iloc[i] / sd3.iloc[i] if sd3.iloc[i] > 0 else np.nan,
                                     trend=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i]))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["ex"] = d["fwd"] - d["drift"]
    d = d.dropna(subset=["mkt", "gap", "br", "mz"])

    def summ(g, col="ex"):
        s = g.groupby("day")[col].sum()
        t = s.mean() / (s.std(ddof=1) / np.sqrt(len(s))) if len(s) > 2 else np.nan
        return pd.Series({"n": len(g), "days": len(s), "mean_%": 100 * g[col].mean(), "t": t,
                          "tot_%": 100 * g["fwd"].mean(), "rel_%": 100 * g["rel"].mean(),
                          "mktfwd_%": 100 * g["mfwd"].mean()})
    out = {}
    up = d[(d.mkt > 0) & (d.br > 0) & (d.gap < 0)]
    dn = d[(d.mkt < 0) & (d.br < 0) & (d.gap > 0)]
    out["uplag_by_h_trend_ag"] = up.groupby(["h", "trend", "ag"]).apply(summ)
    out["dnlag_by_h_trend_ag"] = dn.groupby(["h", "trend", "ag"]).apply(summ)
    for nm, g in [("uplag", up), ("dnlag", dn)]:
        g = g[g.h == 5]
        out[nm + "_h5_mz_tercile"] = g.assign(q=pd.qcut(g["mz"].abs(), 3, labels=False)).groupby("q").apply(summ)
        out[nm + "_h5_by_year"] = g.assign(y=g["day"].str[:4]).groupby("y").apply(summ)
    allh5 = d[d.h == 5]
    allh5 = allh5.assign(q=pd.qcut(allh5["mz"], 5, labels=False))
    out["all_h5_mz_q_by_trend"] = allh5[allh5.trend.isin(["rising", "falling", "choppy"])].groupby(["trend", "q"]).apply(summ)
    return out

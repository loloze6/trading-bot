def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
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
            r1 = L - L.shift(1)
            sd3 = (mkt.rolling(60, min_periods=20).std())
            own = r3["close"]
            gap = own - mkt
            c = b["close"].astype(float)
            for h in [1, 3, 5, 10]:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                for i in idx:
                    if np.isnan(fwd.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, day=str(b["timestamp"].iloc[i])[:10],
                                     fwd=fwd.iloc[i], mkt=mkt.iloc[i], br=breadth.iloc[i], gap=gap.iloc[i],
                                     mz=mkt.iloc[i] / sd3.iloc[i] if sd3.iloc[i] > 0 else np.nan,
                                     trend=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                     fc=b["forecast"].iloc[i]))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["ex"] = d["fwd"] - d["drift"]
    d = d.dropna(subset=["mkt", "gap", "br"])

    def summ(g):
        s = g.groupby("day")["ex"].sum()
        m = g["ex"].mean()
        t = s.mean() / (s.std(ddof=1) / np.sqrt(len(s))) if len(s) > 2 else np.nan
        return pd.Series({"n": len(g), "days": len(s), "mean_ex_%": 100 * m, "t": t,
                          "mean_tot_%": 100 * g["fwd"].mean()})
    d["mside"] = np.where(d["mkt"] > 0, "mktUp", "mktDn")
    d["cside"] = np.where(d["gap"] < 0, "lag", "lead")
    out = {}
    out["by_h_side"] = d.groupby(["h", "mside", "cside"]).apply(summ)
    u = d[(d.h == 5) & (d.mkt > 0) & (d.br > 0)]
    u = u.assign(gq=pd.qcut(u["gap"], 5, labels=False))
    out["h5_up_by_gap_quintile"] = u.groupby("gq").apply(summ)
    dn = d[(d.h == 5) & (d.mkt < 0) & (d.br < 0)]
    dn = dn.assign(gq=pd.qcut(dn["gap"], 5, labels=False))
    out["h5_down_by_gap_quintile"] = dn.groupby("gq").apply(summ)
    lag = d[(d.h == 5) & (d.mkt > 0) & (d.br > 0) & (d.gap < 0)]
    out["h5_uplag_by_trend"] = lag.groupby("trend").apply(summ)
    out["h5_uplag_by_ag"] = lag.groupby("ag").apply(summ)
    out["h5_uplag_by_coin"] = lag.groupby("coin").apply(summ)
    lag = lag.assign(mq=pd.qcut(lag["mz"], 3, labels=False), bq=pd.qcut(lag["br"].rank(method="first"), 3, labels=False))
    out["h5_uplag_by_mktz_tercile"] = lag.groupby("mq").apply(summ)
    out["h5_uplag_by_breadth_tercile"] = lag.groupby("bq").apply(summ)
    # market's own next 5d move after up moves
    a = d[(d.h == 5)]
    a = a.assign(mzq=pd.qcut(a["mz"], 5, labels=False))
    out["h5_all_by_mkt_z_quintile"] = a.groupby("mzq").apply(summ)
    return out

def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            m = b["market_return"].astype(float).fillna(0).values
            lc = np.log(c)
            cm = np.concatenate([[0], np.cumsum(m)])
            n = len(b)
            for t in range(0, n, 5):
                if t + 5 >= n:
                    break
                fwd = lc[t+5] - lc[t] - (cm[t+6] - cm[t+1])
                fwd3 = lc[min(t+3,n-1)] - lc[t] - (cm[min(t+4,n)] - cm[t+1])
                fwdraw = c[t+5] / c[t] - 1
                def lead(k):
                    if t - k < 0: return np.nan
                    return lc[t] - lc[t-k] - (cm[t+1] - cm[t-k+1])
                def raw(k):
                    if t - k < 0: return np.nan
                    return lc[t] - lc[t-k]
                rows.append(dict(coin=coin, win=w, ts=b["timestamp"].iloc[t], fwd=fwd, fwd3=fwd3, fwdraw=fwdraw,
                                 l3=lead(3), l5=lead(5), l10=lead(10), l20=lead(20), r5=raw(5),
                                 tr=b["regime_trend"].iloc[t], ag=b["regime_agitation"].iloc[t]))
    df = pd.DataFrame(rows)
    for k in ["fwd", "fwd3", "fwdraw"]:
        df[k + "_d"] = df[k] - df.groupby("coin")[k].transform("mean")
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    df["year"] = pd.to_datetime(df["ts"]).dt.year
    def tday(s, d):
        g = pd.DataFrame({"s": s, "d": d}).dropna().groupby("d")["s"].sum()
        return g.mean() / (g.std() / np.sqrt(len(g))) if len(g) > 2 else np.nan
    out = {}
    def signed(col, y, groups):
        d = df.dropna(subset=[col, y]).copy()
        d["z"] = d.groupby("coin")[col].transform(lambda x: (x - x.mean()) / x.std())
        d["reg"] = d["tr"].astype(str) + " " + d["ag"].astype(str)
        res = []
        items = [("all", d)]
        for gname in groups:
            items += [(f"{gname}={k}", g) for k, g in d.groupby(gname)]
        for k, g in items:
            s = -g["z"] * g[y]
            res.append(dict(group=k, n=len(g), days=g["day"].nunique(), mean_rev=s.mean(), t_rev=tday(s, g["day"]),
                            corr=g[["z", y]].corr().iloc[0, 1]))
        return pd.DataFrame(res).set_index("group")
    out["l5 reversal (-z*fwd_d) by coin/year/regime"] = signed("l5", "fwd_d", ["coin", "year", "reg"])
    lag = []
    for col in ["l3", "l5", "l10", "l20", "r5"]:
        for y in ["fwd_d", "fwd3_d", "fwdraw_d"]:
            r = signed(col, y, []).loc["all"]
            lag.append(dict(sig=col, y=y, n=r["n"], mean_rev=r["mean_rev"], t_rev=r["t_rev"], corr=r["corr"]))
    out["reversal by lookback and outcome"] = pd.DataFrame(lag)
    # weekday, one value per day (mean over coins), and by year / trend
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            b = data["bars"][coin][w]
            x = x.copy(); x["coin"] = coin
            if len(b) == len(x):
                x["tr"] = pd.Series(b["regime_trend"].values).shift(1).values
            else:
                x["tr"] = np.nan
            dd.append(x)
    dd = pd.concat(dd).dropna(subset=["coin_return"])
    dd["d"] = pd.to_datetime(dd["day"]).dt.floor("D")
    dd["wd"] = dd["d"].dt.dayofweek
    dd["year"] = dd["d"].dt.year
    day = dd.groupby("d").agg(r=("coin_return", "mean"), wd=("wd", "first"), year=("year", "first"))
    g = day.groupby("wd")["r"]
    out["weekday, day-mean of coins"] = pd.DataFrame({"mean_bps": g.mean()*1e4, "n_days": g.count(), "t": g.mean()/(g.std()/np.sqrt(g.count()))})
    day["fs"] = day["wd"].isin([4, 5])
    rr = []
    for y, gg in day.groupby("year"):
        a = gg[gg.fs]["r"]; o = gg[~gg.fs]["r"]
        rr.append(dict(year=y, fri_sat_bps=a.mean()*1e4, other_bps=o.mean()*1e4, n_fs=len(a), t_fs=a.mean()/(a.std()/np.sqrt(len(a)))))
    out["Fri+Sat by year"] = pd.DataFrame(rr).set_index("year")
    rr = []
    for k, gg in dd.groupby("tr"):
        a = gg[gg.wd.isin([4, 5])].groupby("d")["coin_return"].mean()
        o = gg[~gg.wd.isin([4, 5])].groupby("d")["coin_return"].mean()
        rr.append(dict(trend=k, fri_sat_bps=a.mean()*1e4, other_bps=o.mean()*1e4, n=len(a), t=a.mean()/(a.std()/np.sqrt(len(a)))))
    out["Fri+Sat by trend"] = pd.DataFrame(rr).set_index("trend")
    rc = []
    for k, gg in dd.groupby("coin"):
        a = gg[gg.wd.isin([4, 5])]["coin_return"]
        rc.append(dict(coin=k, fri_sat_bps=a.mean()*1e4, t=a.mean()/(a.std()/np.sqrt(len(a)))))
    out["Fri+Sat by coin"] = pd.DataFrame(rc).set_index("coin")
    return out

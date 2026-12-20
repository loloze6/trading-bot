def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            m = b["market_return"].astype(float).fillna(0).values
            lc = np.log(c)
            cm = np.concatenate([[0], np.cumsum(m)])
            n = len(b)
            ret1 = np.r_[np.nan, np.diff(lc)]
            vol20 = pd.Series(ret1).rolling(20).std().values
            for t in range(0, n, 5):
                if t + 5 >= n:
                    break
                fwd = lc[t+5] - lc[t] - (cm[t+6] - cm[t+1])
                fwdraw = c[t+5] / c[t] - 1
                def lead(k):
                    if t - k < 0: return np.nan
                    return lc[t] - lc[t-k] - (cm[t+1] - cm[t-k+1])
                rows.append(dict(coin=coin, win=w, ts=b["timestamp"].iloc[t],
                                 fwd=fwd, fwdraw=fwdraw, l5=lead(5), l20=lead(20), l60=lead(60),
                                 r1=ret1[t], vol=vol20[t], f=b["forecast"].iloc[t],
                                 tr=b["regime_trend"].iloc[t], ag=b["regime_agitation"].iloc[t]))
    df = pd.DataFrame(rows)
    df["fwd_d"] = df["fwd"] - df.groupby("coin")["fwd"].transform("mean")
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    out = {}
    def tday(s, d):
        g = pd.DataFrame({"s": s, "d": d}).dropna().groupby("d")["s"].sum()
        return g.mean() / (g.std() / np.sqrt(len(g))) if len(g) > 2 else np.nan
    def qtable(col, by=None):
        d = df.dropna(subset=[col, "fwd_d"]).copy()
        d["q"] = d.groupby("coin")[col].transform(lambda x: pd.qcut(x, 5, labels=False, duplicates="drop"))
        keys = ["q"] if by is None else [by, "q"]
        r = d.groupby(keys)["fwd_d"].agg(["mean", "count"])
        r["t"] = d.groupby(keys).apply(lambda g: tday(g["fwd_d"], g["day"]))
        return r
    for col in ["l5", "l20", "l60", "vol"]:
        out["quintile " + col + " -> next5 rel"] = qtable(col)
    # slope t of fwd_d on standardized lead by regime
    d = df.dropna(subset=["l20", "fwd_d"]).copy()
    d["z"] = d.groupby("coin")["l20"].transform(lambda x: (x - x.mean()) / x.std())
    d["reg"] = d["tr"] + " " + d["ag"]
    res = []
    for k, g in list(d.groupby("reg")) + list(d.groupby("tr")) + list(d.groupby("ag")) + [("all", d)]:
        s = g["z"] * g["fwd_d"]
        res.append(dict(group=k, n=len(g), days=g["day"].nunique(), mean_z_x_fwd=s.mean(), t=tday(s, g["day"]),
                        corr=g[["z", "fwd_d"]].corr().iloc[0, 1]))
    out["l20 signed by regime"] = pd.DataFrame(res).set_index("group")
    res = []
    for k, g in d.groupby("coin"):
        s = g["z"] * g["fwd_d"]
        res.append(dict(coin=k, n=len(g), corr=g[["z", "fwd_d"]].corr().iloc[0, 1], t=tday(s, g["day"])))
    out["l20 by coin"] = pd.DataFrame(res).set_index("coin")
    d["year"] = pd.to_datetime(d["ts"]).dt.year
    out["l20 by year"] = d.groupby("year").apply(lambda g: pd.Series(dict(n=len(g), corr=g[["z","fwd_d"]].corr().iloc[0,1], t=tday(g["z"]*g["fwd_d"], g["day"]))))
    # book daily by regime and weekday
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            b = data["bars"][coin][w]
            x = x.copy(); x["coin"] = coin
            x["tr"] = b["regime_trend"].values[:len(x)] if len(b) == len(x) else np.nan
            x["ag"] = b["regime_agitation"].values[:len(x)] if len(b) == len(x) else np.nan
            x["tr"] = x["tr"].shift(1); x["ag"] = x["ag"].shift(1)
            dd.append(x)
    dd = pd.concat(dd)
    dd["reg"] = dd["tr"].astype(str) + " " + dd["ag"].astype(str)
    g = dd.dropna(subset=["book_return"]).groupby("reg")
    out["book daily by regime (prev close)"] = pd.DataFrame({"mean_bps": g["book_return"].mean()*1e4, "coin_bps": g["coin_return"].mean()*1e4,
        "n": g.size(), "t": g["book_return"].mean()/(g["book_return"].std()/np.sqrt(g.size()))})
    dd["wd"] = pd.to_datetime(dd["day"]).dt.dayofweek
    g = dd.dropna(subset=["coin_return"]).groupby("wd")["coin_return"]
    out["coin return by weekday"] = pd.DataFrame({"mean_bps": g.mean()*1e4, "n": g.count(), "t": g.mean()/(g.std()/np.sqrt(g.count()))})
    return out

def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    cr_all = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            if len(b) < 60: continue
            cr = b["coin_rank"].astype(float)
            mr = b["market_return"].astype(float)
            cr_all.append(cr.describe().to_frame(coin + "_" + w).T)
            lc = np.log(b["close"].astype(float))
            r1 = lc.diff()
            lmr = np.log1p(mr)
            rel1 = r1 - lmr
            rank24 = cr.rolling(24).mean()
            rank6 = cr.rolling(6).mean()
            rel24 = rel1.rolling(24).sum()
            rel1h = rel1
            fwd = lc.shift(-6) - lc - (lmr.rolling(6).sum().shift(-6))
            fwd24 = lc.shift(-24) - lc - (lmr.rolling(24).sum().shift(-24))
            vol = r1.rolling(24*7).std()
            idx = np.arange(0, len(b), 6)
            d = pd.DataFrame({
                "coin": coin, "w": w,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D").values[idx],
                "hour": pd.to_datetime(b["timestamp"]).dt.hour.values[idx],
                "rank24": rank24.values[idx], "rank6": rank6.values[idx],
                "rank1": cr.values[idx], "rel24": rel24.values[idx], "rel1": rel1h.values[idx],
                "fwd": fwd.values[idx], "fwd24": fwd24.values[idx], "vol": vol.values[idx],
                "trend": b["regime_trend"].values[idx], "agit": b["regime_agitation"].values[idx]})
            rows.append(d)
    df = pd.concat(rows).dropna(subset=["rank24", "fwd"])
    df["fwdx"] = df["fwd"] - df.groupby("coin")["fwd"].transform("mean")
    out["coin_rank dist"] = pd.concat(cr_all)[["mean","std","min","max"]].describe()
    out["n cases"] = len(df)
    def tclust(x, days):
        s = pd.Series(x.values, index=days.values).groupby(level=0).sum()
        n = len(x)
        if n < 3: return np.nan
        se = np.sqrt(len(s)/(len(s)-1) * ((s - x.mean()*pd.Series(days.values).groupby(days.values).size().reindex(s.index).values)**2).sum())/n
        return x.mean()/se
    def tab(col, q=5):
        g = pd.qcut(df[col], q, labels=False, duplicates="drop")
        r = df.groupby(g).agg(lo=(col,"min"), hi=(col,"max"), n=("fwdx","size"), mean_fwd_bps=("fwdx", lambda x: x.mean()*1e4))
        r["t"] = [tclust(df.loc[g==k,"fwdx"], df.loc[g==k,"day"]) for k in r.index]
        return r
    for c in ["rank24","rank6","rank1","rel24","rel1"]:
        out["quintile "+c] = tab(c)
    # graded slope: correlation of fwdx with standardized rank24 by regime
    def corr_by(key):
        rr = df.groupby(key).apply(lambda x: pd.Series({"n": len(x), "corr_rank24": x["rank24"].corr(x["fwdx"]), "corr_rel24": x["rel24"].corr(x["fwdx"]), "corr_rel1": x["rel1"].corr(x["fwdx"])}))
        return rr
    out["by trend"] = corr_by("trend")
    out["by agit"] = corr_by("agit")
    df["volq"] = pd.qcut(df["vol"], 4, labels=False)
    out["by vol quartile"] = corr_by("volq")
    out["by window"] = corr_by("w")
    out["by hour"] = corr_by("hour")
    return out

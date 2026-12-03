def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    allgrid = {}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float)
            r1 = c.pct_change()
            b["fwd5"] = c.shift(-H) / c - 1
            b["fwd10"] = c.shift(-10) / c - 1
            b["fwd2"] = c.shift(-2) / c - 1
            hh = hi.rolling(20).max(); ll = lo.rolling(20).min()
            b["rpos"] = 2 * (c - ll) / (hh - ll) - 1
            b["ret5"] = c / c.shift(5) - 1
            b["ret20"] = c / c.shift(20) - 1
            b["ret1"] = r1
            b["vol20"] = r1.rolling(20).std()
            b["vol60"] = r1.rolling(60).std()
            b["volratio"] = b["vol20"] / b["vol60"]
            b["clv"] = (c - lo) / (hi - lo)
            b["vrel"] = b["volume"] / b["volume"].rolling(20).mean()
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            cc = ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm"))
            # days since entering choppy calm
            grp = (cc != cc.shift()).cumsum()
            b["age"] = cc.groupby(grp).cumcount()
            b["cc"] = cc
            b["ret5_z"] = b["ret5"] / (b["vol20"] * np.sqrt(5))
            b["ret20_z"] = b["ret20"] / (b["vol20"] * np.sqrt(20))
            g = b.iloc[::H].copy()
            g["coin"] = coin; g["win"] = w
            rows.append(g)
    G = pd.concat(rows, ignore_index=True)
    G = G[G["fwd5"].notna()]
    G["mu"] = G.groupby("coin")["fwd5"].transform("mean")
    G["ex"] = G["fwd5"] - G["mu"]
    C = G[G["cc"]].copy()

    def tclust(df, col="ex"):
        s = df.groupby("day")[col].sum()
        n = len(df); m = df[col].mean()
        if len(s) < 3: return np.nan
        se = np.sqrt(((df.groupby("day")[col].apply(lambda x: (x - m).sum()))**2).sum()) / n
        return m / se if se > 0 else np.nan

    def bucket(feat, q=5, df=None):
        df = C if df is None else df
        d = df[df[feat].notna()].copy()
        d["b"] = pd.qcut(d[feat], q, labels=False, duplicates="drop")
        out = d.groupby("b").apply(lambda x: pd.Series({"lo": x[feat].min(), "hi": x[feat].max(), "n": len(x),
              "mean_ex_%": 100 * x["ex"].mean(), "mean_tot_%": 100 * x["fwd5"].mean(), "t": tclust(x)}))
        return out.round(3)

    res = {}
    res["counts"] = pd.Series({"grid_all": len(G), "grid_cc": len(C), "cc_days": C["day"].nunique(),
                               "cc_mean_ex_%": 100 * C["ex"].mean(), "cc_t": tclust(C)}).round(3)
    res["by_rpos"] = bucket("rpos")
    res["by_ret5z"] = bucket("ret5_z")
    res["by_ret20z"] = bucket("ret20_z")
    res["by_volratio"] = bucket("volratio")
    res["by_clv"] = bucket("clv")
    res["by_vrel"] = bucket("vrel")
    res["by_age"] = bucket("age", 4)
    res["by_ret1"] = bucket("ret1")
    res["by_wd"] = C.groupby("wd").apply(lambda x: pd.Series({"n": len(x), "mean_ex_%": 100 * x["ex"].mean(), "t": tclust(x)})).round(3)
    res["by_coin"] = C.groupby("coin").apply(lambda x: pd.Series({"n": len(x), "mean_ex_%": 100 * x["ex"].mean(), "t": tclust(x)})).round(3)
    res["by_win"] = C.groupby("win").apply(lambda x: pd.Series({"n": len(x), "mean_ex_%": 100 * x["ex"].mean(), "t": tclust(x)})).round(3)
    # rank correlations of features with ex in cc
    sp = {}
    for f in ["rpos", "ret5_z", "ret20_z", "volratio", "clv", "vrel", "age", "ret1"]:
        d = C[[f, "ex"]].dropna()
        rho, p = stats.spearmanr(d[f], d["ex"])
        sp[f] = (round(rho, 3), round(p, 4), len(d))
    res["spearman_cc"] = pd.DataFrame(sp, index=["rho", "p", "n"]).T
    return res

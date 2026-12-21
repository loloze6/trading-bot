def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = b[[f"other_close_{k}" for k in range(1, 12) if f"other_close_{k}" in b.columns]].astype(float)
            r3 = c / c.shift(3) - 1
            o3 = oc / oc.shift(3) - 1
            n = o3.notna().sum(axis=1)
            down = (o3 < 0).sum(axis=1) / n.replace(0, np.nan)
            omean = o3.mean(axis=1)
            o1 = (oc / oc.shift(1) - 1).mean(axis=1)
            r1 = c / c.shift(1) - 1
            f5 = c.shift(-5) / c - 1
            idx = np.arange(0, len(b), 5)
            d = pd.DataFrame({"coin": coin, "w": w, "day": pd.to_datetime(b["timestamp"]).dt.floor("D").iloc[idx].values,
                              "r3": r3.iloc[idx].values, "r1": r1.iloc[idx].values, "down": down.iloc[idx].values,
                              "omean": omean.iloc[idx].values, "o1": o1.iloc[idx].values, "f5": f5.iloc[idx].values,
                              "trend": b["regime_trend"].iloc[idx].values, "agit": b["regime_agitation"].iloc[idx].values,
                              "fc": b["forecast"].iloc[idx].values})
            rows.append(d)
    D = pd.concat(rows).dropna(subset=["r3", "down", "f5"])
    D["drift"] = D.groupby("coin")["f5"].transform("mean")
    D["u"] = D["f5"] - D["drift"]
    D["ownsd"] = D.groupby("coin")["f5"].transform("std")
    def tstat(s, days):
        dev = (s - s.mean())
        g = dev.groupby(days.values).sum()
        se = np.sqrt((g ** 2).sum()) / len(s)
        return s.mean() / se if se > 0 else np.nan
    def summ(df, by):
        out = []
        for k, g in df.groupby(by):
            out.append(pd.Series({"n": len(g), "days": g["day"].nunique(), "mean_u%": 100 * g["u"].mean(),
                                  "t": tstat(g["u"], g["day"]), "mean_tot%": 100 * g["f5"].mean()}, name=k))
        return pd.DataFrame(out)
    D["own"] = np.where(D["r3"] < 0, "own_down", "own_up")
    D["same_share"] = np.where(D["r3"] < 0, D["down"], 1 - D["down"])
    D["breadth"] = pd.cut(D["same_share"], [-0.01, 0.34, 0.66, 1.01], labels=["alone", "split", "with_most"])
    D["rel"] = D["r3"] - D["omean"]
    D["relq"] = pd.qcut(D["rel"], 5, labels=["q1", "q2", "q3", "q4", "q5"])
    D["omq"] = pd.qcut(D["omean"], 5, labels=["m1", "m2", "m3", "m4", "m5"])
    D["regime"] = D["trend"].astype(str) + "_" + D["agit"].astype(str)
    res = {}
    res["own x breadth"] = summ(D, ["own", "breadth"])
    res["relative 3d move quintile"] = summ(D, "relq")
    res["others mean 3d move quintile"] = summ(D, "omq")
    res["regime"] = summ(D, "regime")
    res["rel quintile x trend"] = summ(D[D["trend"] != "unknown"], ["trend", "relq"])
    res["others quintile x trend"] = summ(D[D["trend"] != "unknown"], ["trend", "omq"])
    # strength-style correlations
    from scipy import stats
    cor = {}
    for col in ["r3", "rel", "omean", "r1", "o1"]:
        x = D[col]; y = D["u"] / D["ownsd"]
        r, p = stats.spearmanr(x, y)
        cor[col] = r
    res["spearman with next 5d unusual (scaled)"] = pd.Series(cor)
    # book days
    bd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bd.append(d.assign(coin=coin, w=w))
    B = pd.concat(bd)
    B["wd"] = pd.to_datetime(B["day"]).dt.weekday
    res["book by weekday"] = B.groupby("wd")["book_return"].agg(["count", "mean"])
    res["book by window"] = B.groupby("w")["book_return"].agg(["count", "mean"])
    return res

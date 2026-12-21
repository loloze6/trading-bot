def explore(data):
    import pandas as pd, numpy as np
    res = {}
    def tday(s, ts):
        s = s.dropna(); ts = ts.loc[s.index]
        g = (s - s.mean()).groupby(ts).sum()
        n = len(s); d = len(g)
        if d < 3: return np.nan
        se = np.sqrt((g ** 2).sum() * d / (d - 1)) / n
        return s.mean() / se
    for H in [5, 10, 20]:
        rows = []
        for coin, ws in data["bars"].items():
            for w, b in ws.items():
                b = b.reset_index(drop=True)
                c = b["close"].astype(float)
                O = b[[k for k in b.columns if k.startswith("other_close_")]].astype(float)
                o1 = (O / O.shift(1) - 1)
                om1 = o1.mean(axis=1)
                ovol = om1.rolling(60, min_periods=20).std()
                om5 = (O / O.shift(5) - 1).mean(axis=1)
                r1 = c / c.shift(1) - 1
                vol = r1.rolling(60, min_periods=20).std()
                r5 = c / c.shift(5) - 1
                df = pd.DataFrame({"coin": coin, "w": w, "ts": b["timestamp"].astype(str).values,
                                   "om5": om5, "omz": om5 / (ovol * np.sqrt(5)), "r5": r5,
                                   "z5": r5 / (vol * np.sqrt(5)), "rel": r5 - om5,
                                   "fwd": c.shift(-H) / c - 1, "usual": np.nan}).iloc[::H]
                rows.append(df)
        D = pd.concat(rows, ignore_index=True)
        D = D[D["fwd"].notna()]
        D["drift"] = D.groupby("coin")["fwd"].transform("mean")
        D["sd"] = D.groupby("coin")["fwd"].transform("std")
        D["ex"] = D["fwd"] - D["drift"]
        D["str"] = D["ex"] / D["sd"]
        D = D.dropna(subset=["omz", "z5"])
        for var in ["omz", "z5", "om5"]:
            D["q"] = pd.qcut(D[var], 5, labels=False, duplicates="drop")
            out = []
            for k, g in D.groupby("q"):
                out.append(dict(q=k, n=len(g), days=g["ts"].nunique(), ex=g["ex"].mean(),
                                strength=g["str"].mean(), t=tday(g["ex"], g["ts"])))
            res[f"H{H}_{var}_quint"] = pd.DataFrame(out)
        if H == 10:
            # top quintile omz and z5 by window group and by coin
            for var in ["omz", "z5"]:
                top = D[D[var] >= D[var].quantile(0.8)]
                wn = top["w"].str[1:].astype(int)
                top = top.assign(wg=pd.cut(wn, [0, 9, 13, 16, 18], labels=["w1-9", "w10-13", "w14-16", "w17-18"]))
                res[f"H10_{var}_top_by_wgroup"] = top.groupby("wg", observed=True)["ex"].agg(["count", "mean"])
                res[f"H10_{var}_top_by_coin"] = top.groupby("coin")["ex"].agg(["count", "mean"])
            # joint: coin's own z5 within strong broad move vs not
            D["bm"] = np.where(D["omz"] >= D["omz"].quantile(0.8), "broad_up_top", "rest")
            D["zq3"] = pd.qcut(D["z5"], 3, labels=["low", "mid", "high"])
            out = []
            for k, g in D.groupby(["bm", "zq3"], observed=True):
                out.append(dict(key=str(k), n=len(g), days=g["ts"].nunique(), ex=g["ex"].mean(), t=tday(g["ex"], g["ts"])))
            res["H10_broad_x_own"] = pd.DataFrame(out)
            res["H10_spearman"] = pd.Series({v: D[[v, "ex"]].corr("spearman").iloc[0, 1] for v in ["omz", "z5", "rel", "om5"]})
    return res

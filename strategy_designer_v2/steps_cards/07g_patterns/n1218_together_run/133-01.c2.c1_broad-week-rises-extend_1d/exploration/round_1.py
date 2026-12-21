def explore(data):
    import pandas as pd, numpy as np
    H = 10
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            o5 = O / O.shift(5) - 1
            valid = o5.notna().sum(axis=1)
            share = (o5 > 0).sum(axis=1) / valid.replace(0, np.nan)
            omean = o5.mean(axis=1)
            r5 = c / c.shift(5) - 1
            r1 = c / c.shift(1) - 1
            o1 = (O / O.shift(1) - 1).mean(axis=1)
            vol = r1.rolling(60, min_periods=20).std()
            fwd = c.shift(-H) / c - 1
            df = pd.DataFrame({"coin": coin, "w": w, "ts": b["timestamp"].astype(str).values,
                               "r5": r5, "share": share, "omean5": omean, "rel5": r5 - omean,
                               "vol": vol, "fwd": fwd, "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "fc": b["forecast"], "pos": b["postRebalance_current_allocation"],
                               "wd": pd.to_datetime(b["timestamp"]).dt.weekday})
            df = df.iloc[::H]
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    D = D[D["fwd"].notna()]
    D["drift"] = D.groupby("coin")["fwd"].transform("mean")
    D["ex"] = D["fwd"] - D["drift"]
    D = D[D["r5"].notna() & D["share"].notna()]
    D["z5"] = D["r5"] / (D["vol"] * np.sqrt(5))

    def tday(s, ts):
        g = (s - s.mean()).groupby(ts).sum()
        n = len(s); d = len(g)
        if d < 3: return np.nan
        se = np.sqrt((g ** 2).sum() * d / (d - 1)) / n
        return s.mean() / se

    def summ(df, by):
        out = []
        for k, g in df.groupby(by, observed=True):
            out.append(dict(key=str(k), n=len(g), days=g["ts"].nunique(), mean_ex=g["ex"].mean(),
                            t=tday(g["ex"], g["ts"]), mean_fwd=g["fwd"].mean()))
        return pd.DataFrame(out)

    D["dir"] = np.where(D["r5"] > 0, "up", "down")
    D["sb"] = pd.cut(D["share"], [-0.01, 0.25, 0.5, 0.75, 1.01], labels=["<=25", "25-50", "50-75", ">75"])
    res = {}
    res["dir_x_share"] = summ(D, ["dir", "sb"])
    D["relq"] = pd.qcut(D["rel5"], 5, labels=False)
    res["rel5_quintile"] = summ(D, "relq")
    D["omq"] = pd.qcut(D["omean5"], 5, labels=False)
    res["others_mean5_quintile"] = summ(D, "omq")
    D["zq"] = pd.qcut(D["z5"], 5, labels=False)
    res["z5_quintile"] = summ(D.dropna(subset=["z5"]), "zq")
    res["regime"] = summ(D, ["trend", "agit"])
    res["weekday"] = summ(D, "wd")
    # lone move: big |rel5| with share against or split
    D["absq"] = pd.qcut(D["r5"].abs(), 3, labels=["small", "mid", "big"])
    D["with"] = np.where(np.sign(D["r5"]) == np.sign(D["omean5"]), "with", "against")
    res["size_x_with_signed"] = summ(D.assign(ex=D["ex"] * np.sign(D["r5"])), ["absq", "with"])
    res["corr"] = pd.Series({"spearman_rel5_ex": D[["rel5", "ex"]].corr("spearman").iloc[0, 1],
                             "spearman_om5_ex": D[["omean5", "ex"]].corr("spearman").iloc[0, 1],
                             "spearman_r5_ex": D[["r5", "ex"]].corr("spearman").iloc[0, 1], "n": len(D)})
    return res

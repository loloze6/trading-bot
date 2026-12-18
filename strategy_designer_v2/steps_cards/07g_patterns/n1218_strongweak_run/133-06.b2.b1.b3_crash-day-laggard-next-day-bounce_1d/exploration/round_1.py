def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [col for col in b.columns if col.startswith("other_close_")]
            O = b[oc].astype(float)
            lo = np.log(O / O.shift(1))
            lc = np.log(c / c.shift(1))
            allm = pd.concat([lo, lc.rename("self")], axis=1)
            mkt = allm.mean(axis=1, skipna=True)
            oth = lo.mean(axis=1, skipna=True)
            oth5 = np.log(O / O.shift(5)).mean(axis=1, skipna=True)
            lc5 = np.log(c / c.shift(5))
            df = pd.DataFrame({
                "coin": coin, "win": w, "ts": b["timestamp"],
                "r": lc, "mkt": mkt, "lag": lc - oth, "lag5": lc5 - oth5, "mkt5": oth5,
                "f1": c.shift(-1) / c - 1, "f3": c.shift(-3) / c - 1,
                "fc": b["forecast"].astype(float),
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "pos": np.arange(len(b)),
            })
            # market's own next-day move (others)
            df["mf1"] = (O.shift(-1) / O - 1).mean(axis=1, skipna=True)
            # 60-day std of market move for standardising
            df["mz"] = (mkt - mkt.rolling(60, min_periods=20).mean()) / mkt.rolling(60, min_periods=20).std()
            df["lz"] = (df["lag"] - df["lag"].rolling(60, min_periods=20).mean()) / df["lag"].rolling(60, min_periods=20).std()
            df["vol20"] = lc.rolling(20).std()
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    D["year"] = pd.to_datetime(D["ts"]).dt.year
    D["wd"] = pd.to_datetime(D["ts"]).dt.dayofweek
    drift = D.groupby("coin")["f1"].mean()
    D["x1"] = D["f1"] - D["coin"].map(drift)
    drift3 = D[D["pos"] % 3 == 0].groupby("coin")["f3"].mean()
    D["x3"] = D["f3"] - D["coin"].map(drift3)

    def ct(s, ts):
        s = s.dropna(); 
        if len(s) < 5: return np.nan
        g = (s - s.mean()).groupby(ts.loc[s.index]).sum()
        G = len(g)
        se = np.sqrt((g ** 2).sum() * G / (G - 1)) / len(s)
        return s.mean() / se

    def summ(df, col, by):
        out = []
        for k, g in df.groupby(by, observed=True):
            s = g[col].dropna()
            out.append({"grp": str(k), "n": len(s), "days": g.loc[s.index, "ts"].nunique(),
                        "mean%": round(100 * s.mean(), 3), "t": round(ct(s, g["ts"]), 2)})
        return pd.DataFrame(out)

    res = {}
    D["mzb"] = pd.cut(D["mz"], [-99, -2, -1, -0.3, 0.3, 1, 2, 99])
    D["lzb"] = pd.cut(D["lz"], [-99, -1.5, -0.5, 0.5, 1.5, 99])
    res["x1 by market z (all bars)"] = summ(D, "x1", "mzb")
    res["x1 by coin-lag z (all bars)"] = summ(D, "x1", "lzb")
    up = D[D["mz"] > 1]
    res["x1 on market up >1z by lag z"] = summ(up, "x1", "lzb")
    dn = D[D["mz"] < -1]
    res["x1 on market down <-1z by lag z"] = summ(dn, "x1", "lzb")
    res["x1 on market down <-1z by trend"] = summ(dn, "x1", "trend")
    res["x1 on market down <-1z by agit"] = summ(dn, "x1", "agit")
    res["x1 on market up >1z by trend"] = summ(up, "x1", "trend")
    g3 = D[D["pos"] % 3 == 0]
    res["x3 (3-day, nonoverlap) by market z"] = summ(g3, "x3", "mzb")
    D["l5b"] = pd.cut(D["lag5"].groupby(D["coin"]).transform(lambda s: (s - s.mean()) / s.std()), [-99, -1.5, -0.5, 0.5, 1.5, 99])
    res["x3 by 5-day lag z (nonoverlap 3)"] = summ(D[D["pos"] % 3 == 0], "x3", "l5b")
    res["x1 by weekday (all bars)"] = summ(D, "x1", "wd")
    act = D[D["alloc"].abs() > 0]
    res["x1 when in position by trend"] = summ(act, "x1", "trend")
    res["x1 when in position by agit"] = summ(act, "x1", "agit")
    res["x1 when in position by year"] = summ(act, "x1", "year")
    return res

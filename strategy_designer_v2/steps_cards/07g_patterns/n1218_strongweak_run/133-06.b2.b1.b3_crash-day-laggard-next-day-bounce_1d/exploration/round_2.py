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
            mkt = pd.concat([lo, lc.rename("self")], axis=1).mean(axis=1, skipna=True)
            oth = lo.mean(axis=1, skipna=True)
            df = pd.DataFrame({
                "coin": coin, "win": w, "ts": b["timestamp"],
                "r": lc, "mkt": mkt, "lag": lc - oth,
                "f1": c.shift(-1) / c - 1, "f2": c.shift(-2) / c - 1,
                "fc": b["forecast"].astype(float),
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "pos": np.arange(len(b)),
            })
            df["mz"] = (mkt - mkt.rolling(60, min_periods=20).mean()) / mkt.rolling(60, min_periods=20).std()
            df["lz"] = (df["lag"] - df["lag"].rolling(60, min_periods=20).mean()) / df["lag"].rolling(60, min_periods=20).std()
            df["mf1"] = (O.shift(-1) / O - 1).mean(axis=1, skipna=True)
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    D["year"] = pd.to_datetime(D["ts"]).dt.year
    D["x1"] = D["f1"] - D["coin"].map(D.groupby("coin")["f1"].mean())
    d2 = D[D["pos"] % 2 == 0].groupby("coin")["f2"].mean()
    D["x2"] = D["f2"] - D["coin"].map(d2)
    D["reg"] = D["trend"].astype(str) + " " + D["agit"].astype(str)

    def ct(s, ts):
        s = s.dropna()
        if len(s) < 5: return np.nan
        g = (s - s.mean()).groupby(ts.loc[s.index]).sum()
        G = len(g)
        se = np.sqrt((g ** 2).sum() * G / (G - 1)) / len(s)
        return s.mean() / se

    def summ(df, col, by):
        out = []
        for k, g in df.groupby(by, observed=True):
            s = g[col].dropna()
            if len(s) < 5: continue
            out.append({"grp": str(k), "n": len(s), "days": g.loc[s.index, "ts"].nunique(),
                        "mean%": round(100 * s.mean(), 3), "t": round(ct(s, g["ts"]), 2)})
        return pd.DataFrame(out)

    res = {}
    D["mzb"] = pd.cut(D["mz"], [-99, -1, 0, 0.5, 1, 1.5, 2, 99])
    fall = D[D["trend"] == "falling"]
    res["falling: x1 by market z"] = summ(fall, "x1", "mzb")
    res["falling: x1 by market z, nonoverlap x2"] = summ(fall[fall["pos"] % 2 == 0], "x2", "mzb")
    fu = fall[fall["mz"] > 1]
    res["falling, mkt>1z: by agit"] = summ(fu, "x1", "agit")
    res["falling, mkt>1z: by year"] = summ(fu, "x1", "year")
    res["falling, mkt>1z: by coin"] = summ(fu, "x1", "coin")
    # market's own next-day move after rally in falling coins
    res["falling, mkt>1z: others' next day mean%"] = summ(fu, "mf1", "agit")
    # leaders on rally days
    D["lzb"] = pd.cut(D["lz"], [-99, 0, 1, 1.5, 2, 99])
    up = D[D["mz"] > 1]
    res["mkt>1z, lag z>1: by trend"] = summ(up[up["lz"] > 1], "x1", "trend")
    res["mkt>1z, lag z>1.5: by year"] = summ(up[up["lz"] > 1.5], "x1", "year")
    res["all days lag z>1.5 by mkt sign"] = summ(D[D["lz"] > 1.5], "x1", pd.cut(D.loc[D["lz"] > 1.5, "mz"], [-99, -1, 0, 1, 99]))
    act = D[D["alloc"].abs() > 0]
    res["in position: by trend x agit"] = summ(act, "x1", "reg")
    ag = act[act["agit"] == "agitated"]
    res["in position agitated: by year"] = summ(ag, "x1", "year")
    res["in position agitated: by forecast"] = summ(ag, "x1", pd.cut(ag["fc"], [0, 2, 5, 10, 21]))
    res["in position calm: by forecast"] = summ(act[act["agit"] == "calm"], "x1", pd.cut(act.loc[act["agit"] == "calm", "fc"], [0, 2, 5, 10, 21]))
    return res

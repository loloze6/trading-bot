def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            if len(b) < 100: continue
            ts = pd.to_datetime(b["timestamp"], utc=True)
            c = b["close"]
            r = (b["high"] - b["low"])
            ratio = r / r.rolling(84, min_periods=42).mean()
            fwd6 = c.shift(-6) / c - 1
            past6 = c / c.shift(6) - 1
            vol84 = c.pct_change().rolling(84, min_periods=42).std()
            past6z = past6 / (vol84 * np.sqrt(6))
            ret60 = c / c.shift(360) - 1
            df = pd.DataFrame({"coin": coin, "w": w, "wn": int(w[1:]), "pos": np.arange(len(b)),
                               "rising": (b["regime"] != "chop"), "ratio": ratio, "fwd6": fwd6,
                               "past6z": past6z, "ret60": ret60, "day": ts.dt.floor("D"), "year": ts.dt.year})
            rows.append(df)
    A = pd.concat(rows, ignore_index=True).dropna(subset=["fwd6"])
    G = A[A["pos"] % 6 == 0].copy()
    drift = G.groupby("coin")["fwd6"].mean()
    G["ex"] = G["fwd6"] - G["coin"].map(drift)
    rdrift = G[G["rising"]].groupby("coin")["fwd6"].mean()
    G["ex_r"] = G["fwd6"] - G["coin"].map(rdrift)

    def slope(df, x, y="ex"):
        d = df.dropna(subset=[x, y])
        if len(d) < 30: return pd.Series({"n": len(d), "slope": np.nan, "t_day": np.nan})
        xm = d[x] - d[x].mean()
        b = (xm * d[y]).sum() / (xm ** 2).sum()
        res = d[y] - d[y].mean() - b * xm
        s = (xm * res).groupby(d["day"]).sum()
        se = np.sqrt((s ** 2).sum()) / (xm ** 2).sum()
        return pd.Series({"n": len(d), "slope": b, "t_day": b / se})

    def summ(df, key, y="ex"):
        def f(x):
            d = x.groupby("day")[y].sum()
            return pd.Series({"n": len(x), "mean_%": 100 * x[y].mean(),
                              "t_day": d.mean() / (d.std(ddof=1) / np.sqrt(len(d))) if len(d) > 2 else np.nan})
        return df.groupby(key).apply(f)

    G["lr"] = np.log(G["ratio"].clip(lower=0.05))
    R = G[G["rising"]].copy(); N = G[~G["rising"]].copy()
    out = {}
    out["slope ex on log ratio: rising / not"] = pd.DataFrame({"rising": slope(R, "lr"), "not": slope(N, "lr"),
                                                              "rising_exr": slope(R, "lr", "ex_r")})
    R["nq"] = R.groupby("coin")["ratio"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["rising quintile vs rising drift"] = summ(R, ["nq"], "ex_r")
    out["rising slope by coin"] = R.groupby("coin").apply(lambda d: slope(d, "lr", "ex_r"))
    R["half"] = np.where(R["wn"] <= 9, "w1-9", "w10-18")
    out["rising slope by half"] = R.groupby("half").apply(lambda d: slope(d, "lr", "ex_r"))
    out["rising slope by year"] = R.groupby("year").apply(lambda d: slope(d, "lr", "ex_r"))
    # reversal outside rising
    N["tr"] = pd.cut(N["ret60"], [-np.inf, -0.10, 0.10, np.inf], labels=["falling", "choppy", "rising?"])
    out["not-rising: slope ex on past6z by trend"] = N.groupby("tr").apply(lambda d: slope(d, "past6z"))
    out["not-rising past6z slope by half"] = N.assign(half=np.where(N["wn"] <= 9, "w1-9", "w10-18")).groupby("half").apply(lambda d: slope(d, "past6z"))
    out["not-rising past6z slope by coin"] = N.groupby("coin").apply(lambda d: slope(d, "past6z"))
    out["rising past6z slope"] = slope(R, "past6z", "ex_r").to_frame("rising")
    return out

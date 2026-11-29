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
            vol84 = c.pct_change().rolling(84, min_periods=42).std()
            vol180 = c.pct_change().rolling(180, min_periods=90).std()
            volrank = vol180.rolling(360, min_periods=120).rank(pct=True)
            past6 = c / c.shift(6) - 1
            df = pd.DataFrame({"coin": coin, "wn": int(w[1:]), "pos": np.arange(len(b)),
                               "rising": (b["regime"] != "chop"), "ratio": ratio,
                               "fwd6": c.shift(-6) / c - 1, "fwd12": c.shift(-12) / c - 1,
                               "past6z": past6 / (vol84 * np.sqrt(6)), "ret60": c / c.shift(360) - 1,
                               "agit": volrank > 0.5, "day": ts.dt.floor("D")})
            rows.append(df)
    A = pd.concat(rows, ignore_index=True).dropna(subset=["fwd6"])
    G = A[A["pos"] % 6 == 0].copy()
    drift = G.groupby("coin")["fwd6"].mean()
    G["ex"] = G["fwd6"] - G["coin"].map(drift)
    rdrift = G[G["rising"]].groupby("coin")["fwd6"].mean()
    G["ex_r"] = G["fwd6"] - G["coin"].map(rdrift)

    def summ(df, key, y):
        def f(x):
            x = x.dropna(subset=[y])
            d = x.groupby("day")[y].sum()
            return pd.Series({"n": len(x), "days": len(d), "mean_%": 100 * x[y].mean(),
                              "t_day": d.mean() / (d.std(ddof=1) / np.sqrt(len(d))) if len(d) > 2 else np.nan})
        return df.groupby(key).apply(f)

    def slope(df, x, y):
        d = df.dropna(subset=[x, y])
        if len(d) < 30: return pd.Series({"n": len(d), "slope": np.nan, "t_day": np.nan})
        xm = d[x] - d[x].mean()
        b = (xm * d[y]).sum() / (xm ** 2).sum()
        res = d[y] - d[y].mean() - b * xm
        s = (xm * res).groupby(d["day"]).sum()
        se = np.sqrt((s ** 2).sum()) / (xm ** 2).sum()
        return pd.Series({"n": len(d), "slope": b, "t_day": b / se})

    R = G[G["rising"]].copy()
    R["nq"] = R.groupby("coin")["ratio"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    R["half"] = np.where(R["wn"] <= 9, "w1-9", "w10-18")
    out = {}
    out["rising nq: total fwd6"] = summ(R, ["nq"], "fwd6")
    out["rising nq x agit: ex_r"] = summ(R.dropna(subset=["agit"]), ["agit", "nq"], "ex_r")
    out["rising nq x half: ex_r"] = summ(R, ["half", "nq"], "ex_r")
    out["rising nq: total fwd12"] = summ(R, ["nq"], "fwd12")
    N = G[(~G["rising"]) & (G["ret60"] < -0.10)].copy()
    N["pz"] = pd.cut(N["past6z"], [-np.inf, -2, -1, 0, 1, 2, np.inf])
    out["falling: total fwd6 by past6z"] = summ(N, ["pz"], "fwd6")
    out["falling: past6z slope by agit"] = N.dropna(subset=["agit"]).groupby("agit").apply(lambda d: slope(d, "past6z", "ex"))
    out["falling: past6z bins x agit ex"] = summ(N.dropna(subset=["agit"]), ["agit", "pz"], "ex")
    return out

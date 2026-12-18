def explore(data):
    import numpy as np, pandas as pd
    rows = []
    bars = data["bars"]
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            lc = np.log(c)
            olr = []
            for k in range(1, 12):
                if f"other_close_{k}" in df.columns:
                    oc = pd.to_numeric(df[f"other_close_{k}"], errors="coerce")
                    olr.append(np.log(oc).diff(3))
            om = pd.concat(olr, axis=1)
            mkt = om.mean(axis=1, skipna=True)
            breadth = (np.sign(om).where(om.notna())).mean(axis=1)
            own = lc.diff(3)
            ownvol = own.abs().rolling(60, min_periods=20).mean().shift(1)
            mktvol = mkt.abs().rolling(60, min_periods=20).mean().shift(1)
            own10 = lc.diff(10)
            own10s = own10 / (lc.diff(1).rolling(60, min_periods=20).std() * np.sqrt(10))
            fwd = c.shift(-3) / c - 1
            ts = pd.to_datetime(df["timestamp"])
            g = pd.DataFrame({"coin": coin, "win": w, "wn": int(w[1:]), "day": ts.dt.floor("D"),
                              "year": ts.dt.year, "mkts": mkt / mktvol, "owns": own / ownvol,
                              "own10s": own10s, "gap": (mkt - own) / ownvol, "breadth": breadth,
                              "fwd": fwd, "trend": df["regime_trend"], "agit": df["regime_agitation"]})
            rows.append(g.iloc[::3])
    X = pd.concat(rows, ignore_index=True).dropna(subset=["fwd", "mkts", "owns"])
    X["ufwd"] = X["fwd"] - X.groupby("coin")["fwd"].transform("mean")
    X["box"] = X["trend"] + " " + X["agit"]

    def clus(v, days):
        s = pd.Series(v.values, index=days.values)
        dev = s - s.mean()
        ds = dev.groupby(level=0).sum()
        G = len(ds); n = len(s)
        if G < 3: return s.mean(), np.nan, n, G
        se = np.sqrt(G / (G - 1) * (ds ** 2).sum()) / n
        return s.mean(), s.mean() / se, n, G

    out = {}
    res = []
    for b, sub in X.groupby("box"):
        for sig in ["mkts", "owns", "own10s", "breadth", "gap"]:
            s = sub[sig].clip(-5, 5)
            m, t, n, G = clus(s * sub["ufwd"], sub["day"])
            res.append({"box": b, "sig": sig, "mean": m, "t": t, "n": n, "days": G})
    out["by box"] = pd.DataFrame(res)
    # rising: own scaled move halves of windows
    res = []
    for tr in ["rising", "falling"]:
        for half, sub in [("w1-9", X[(X.trend == tr) & (X.wn <= 9)]), ("w10-18", X[(X.trend == tr) & (X.wn > 9)])]:
            for sig in ["owns", "own10s", "breadth"]:
                m, t, n, G = clus(sub[sig].clip(-5, 5) * sub["ufwd"], sub["day"])
                res.append({"trend": tr, "half": half, "sig": sig, "mean": m, "t": t, "n": n, "days": G})
    out["halves"] = pd.DataFrame(res)
    # rising: own move quintile with t, and total fwd
    R = X[X.trend == "rising"].copy()
    R["q"] = pd.qcut(R["owns"], 5, labels=False, duplicates="drop")
    out["rising own quintile"] = R.groupby("q").agg(owns=("owns", "mean"), ufwd=("ufwd", "mean"),
                                                    fwd=("fwd", "mean"), sd=("ufwd", "std"), n=("ufwd", "size"))
    F = X[X.trend == "falling"].copy()
    F["q"] = pd.qcut(F["breadth"], 5, labels=False, duplicates="drop")
    out["falling breadth quintile"] = F.groupby("q").agg(br=("breadth", "mean"), ufwd=("ufwd", "mean"),
                                                         fwd=("fwd", "mean"), sd=("ufwd", "std"), n=("ufwd", "size"))
    out["usual 3d move sd"] = X["fwd"].std()
    return out

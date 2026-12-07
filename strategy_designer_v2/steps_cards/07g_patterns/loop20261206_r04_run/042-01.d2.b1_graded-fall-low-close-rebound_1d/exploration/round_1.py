def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]; v = b["volume"]
            r1 = c.pct_change()
            sd20 = r1.rolling(20, min_periods=15).std()
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "ts": pd.to_datetime(b["timestamp"]),
                "fwd1": c.shift(-1) / c - 1,
                "fwd3": c.shift(-3) / c - 1,
                "r1z": r1 / sd20,
                "r3z": (c / c.shift(3) - 1) / (sd20 * np.sqrt(3)),
                "r5z": (c / c.shift(5) - 1) / (sd20 * np.sqrt(5)),
                "r10z": (c / c.shift(10) - 1) / (sd20 * np.sqrt(10)),
                "loc": (c - l) / (h - l).replace(0, np.nan),
                "rangez": ((h - l) / c) / sd20,
                "bodyz": ((c - o) / o) / sd20,
                "volr": v / v.rolling(20, min_periods=15).mean(),
                "dd20": c / c.rolling(20, min_periods=15).max() - 1,
                "sd20": sd20,
                "reg": b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str),
                "fc": b["forecast"],
            })
            # number of consecutive down closes
            down = (r1 < 0).astype(int)
            grp = (down == 0).cumsum()
            df["downrun"] = down.groupby(grp).cumsum()
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    A["day"] = A["ts"].dt.floor("D")
    drift = A.groupby("coin")["fwd1"].mean()
    A["ex1"] = A["fwd1"] - A["coin"].map(drift)
    A["exs"] = A["ex1"] / A["sd20"]
    out = {}
    out["regime counts"] = A.groupby("reg")["ex1"].agg(["count", "mean"])
    F = A[A["reg"] == "falling agitated"].dropna(subset=["ex1"]).copy()
    out["n FA bars"] = len(F)

    def clus_corr(df, x, y="ex1"):
        d = df.dropna(subset=[x, y])
        if len(d) < 30: return (np.nan, np.nan, len(d))
        xs = (d[x] - d[x].mean()) / d[x].std()
        X = np.column_stack([np.ones(len(d)), xs.values])
        beta, *_ = np.linalg.lstsq(X, d[y].values, rcond=None)
        res = d[y].values - X @ beta
        sc = pd.DataFrame(X * res[:, None]).groupby(d["day"].values).sum().values
        XtXi = np.linalg.inv(X.T @ X)
        V = XtXi @ (sc.T @ sc) @ XtXi
        return (beta[1], beta[1] / np.sqrt(V[1, 1]), len(d))

    feats = ["r1z", "r3z", "r5z", "r10z", "loc", "rangez", "bodyz", "volr", "dd20", "downrun", "sd20"]
    tab = []
    for f in feats:
        for regname, D in [("FA", F), ("all", A.dropna(subset=["ex1"]))]:
            s, t, n = clus_corr(D, f)
            tab.append([f, regname, s, t, n])
    out["slope per 1sd feature (ex1), day-clustered t"] = pd.DataFrame(tab, columns=["feat", "set", "slope", "t", "n"])

    def qtab(D, f, q=5, y="ex1"):
        d = D.dropna(subset=[f, y]).copy()
        d["q"] = pd.qcut(d[f].rank(method="first"), q, labels=False)
        g = d.groupby("q")[y]
        return pd.DataFrame({"mean": g.mean(), "t": g.mean() / (g.std() / np.sqrt(g.count())), "n": g.count(), "fmean": d.groupby("q")[f].mean()})
    for f in ["r1z", "r5z", "r10z", "loc", "rangez", "volr", "dd20", "sd20"]:
        out["FA quintiles " + f] = qtab(F, f)
    F["wd"] = F["ts"].dt.weekday
    g = F.groupby("wd")["ex1"]
    out["FA weekday"] = pd.DataFrame({"mean": g.mean(), "t": g.mean() / (g.std() / np.sqrt(g.count())), "n": g.count()})
    g = F.groupby("win")["ex1"]
    out["FA by window"] = pd.DataFrame({"mean": g.mean(), "n": g.count()})
    g = F.groupby("coin")["ex1"]
    out["FA by coin"] = pd.DataFrame({"mean": g.mean(), "t": g.mean() / (g.std() / np.sqrt(g.count())), "n": g.count()})
    # in-position vs not
    F["inpos"] = F["fc"] > 0
    g = F.groupby("inpos")["ex1"]
    out["FA in pos vs not"] = pd.DataFrame({"mean": g.mean(), "n": g.count()})
    return out

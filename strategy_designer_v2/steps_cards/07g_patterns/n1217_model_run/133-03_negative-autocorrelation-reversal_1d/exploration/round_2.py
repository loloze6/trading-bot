def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(60, min_periods=20).std()
            rho = r.rolling(60, min_periods=40).apply(lambda x: pd.Series(x).autocorr(1), raw=True)
            d = pd.DataFrame({"coin": coin, "w": w, "wn": int(w[1:]),
                              "ts": pd.to_datetime(b["timestamp"]), "r": r, "z": r / sd, "rho": rho,
                              "sd": sd, "trend": b["regime_trend"], "agit": b["regime_agitation"],
                              "pos": np.arange(len(b))})
            for h in [1, 3, 5]:
                d["f%d" % h] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True).dropna(subset=["r", "z"])
    D["day"] = D["ts"].dt.floor("D")
    out = {}

    def tday(df, col):
        x = df[[col, "day"]].dropna()
        if len(x) < 5:
            return np.nan, np.nan, len(x), 0
        g = x.groupby("day")[col].sum()
        m = x[col].mean()
        se = g.std(ddof=1) * np.sqrt(len(g)) / len(x)
        return m, (m / se if se > 0 else np.nan), len(x), len(g)

    for h in [1, 3, 5]:
        mu = D.groupby("coin").apply(lambda g: g.loc[g["pos"] % h == 0, "f%d" % h].mean())
        D["ex%d" % h] = D["f%d" % h] - D["coin"].map(mu)
        D["exs%d" % h] = D["ex%d" % h] / (D["sd"] * np.sqrt(h))

    D["zb"] = pd.cut(D["z"], [-99, -2, -1.5, -1, 1, 1.5, 2, 99])
    # 1. choppy and rising: next excess by z bucket at horizons 1,3,5 on grid
    res = []
    for tr in ["choppy", "rising", "falling"]:
        for k, g in D[D["trend"] == tr].groupby("zb", observed=True):
            row = [tr, str(k)]
            for h in [1, 3, 5]:
                gg = g[g["pos"] % h == 0]
                m, t, n, nd = tday(gg, "ex%d" % h)
                row += [m, t, n]
            res.append(row)
    out["ex by trend x z, h1/h3/h5 grid"] = pd.DataFrame(res, columns=["trend", "z", "m1", "t1", "n1", "m3", "t3", "n3", "m5", "t5", "n5"])

    # 2. graded: regression of scaled excess on z within each trend, h=1 (all bars)
    res = []
    for tr in ["choppy", "rising", "falling"]:
        g = D[(D["trend"] == tr)].dropna(subset=["exs1"])
        for nm, sub in [("z<0", g[g["z"] < 0]), ("z>0", g[g["z"] > 0])]:
            sl = stats.linregress(sub["z"], sub["exs1"])
            res.append((tr, nm, sl.slope, sl.slope / sl.stderr, len(sub)))
    out["slope of next scaled ex on z"] = pd.DataFrame(res, columns=["trend", "side", "slope", "t", "n"])

    # 3. stability: choppy big down and rising big up by window halves and coins
    res = []
    for nm, mask in [("choppy z<-1.5", (D["trend"] == "choppy") & (D["z"] < -1.5)),
                     ("rising z>1.5", (D["trend"] == "rising") & (D["z"] > 1.5)),
                     ("rising z<-1.5", (D["trend"] == "rising") & (D["z"] < -1.5)),
                     ("all z<-1.5", D["z"] < -1.5)]:
        g = D[mask]
        for half, gh in [("w1-9", g[g["wn"] <= 9]), ("w10-18", g[g["wn"] > 9])]:
            m, t, n, nd = tday(gh, "ex1")
            res.append((nm, half, m, t, n))
        cm = g.groupby("coin")["ex1"].mean()
        res.append((nm, "coins positive", (cm > 0).sum(), len(cm), len(g)))
    out["stability of big-move cells"] = pd.DataFrame(res, columns=["cell", "part", "m", "t", "n"])

    # 4. rho anomaly stability
    D["rev"] = -np.sign(D["r"]) * D["ex1"]
    D["rhob"] = pd.cut(D["rho"], [-1, -0.05, 0.05, 0.15, 1])
    res = []
    for k, g in D.groupby("rhob", observed=True):
        for half, gh in [("w1-9", g[g["wn"] <= 9]), ("w10-18", g[g["wn"] > 9])]:
            m, t, n, nd = tday(gh, "rev")
            res.append((str(k), half, m, t, n))
    out["reversal by rho, window halves"] = pd.DataFrame(res, columns=["rho", "part", "rev", "t", "n"])

    # 5. absolute z (any direction) -> next excess (long after any large move?)
    D["az"] = pd.cut(D["z"].abs(), [0, 0.5, 1, 1.5, 2, 3, 99])
    res = []
    for k, g in D.groupby("az", observed=True):
        m, t, n, nd = tday(g, "ex1")
        m3, t3, n3, _ = tday(g[g["pos"] % 3 == 0], "ex3")
        res.append((str(k), m, t, n, m3, t3, n3))
    out["next ex by |z|"] = pd.DataFrame(res, columns=["|z|", "m1", "t1", "n1", "m3", "t3", "n3"])
    return out

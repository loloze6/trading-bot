def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [3, 5, 10, 15]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allret = {h: [] for h in H}
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float); op = b["open"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20, min_periods=15).std()
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "width": ((hi - lo) / c) / sd,
                "cloc": (c - lo) / (hi - lo).replace(0, np.nan),
                "ret1": r / sd,
                "ret5": (c / c.shift(5) - 1) / (sd * np.sqrt(5)),
                "ret20": (c / c.shift(20) - 1) / (sd * np.sqrt(20)),
                "dhigh20": (c / hi.rolling(20).max() - 1) / sd,
                "volr": b["volume"] / b["volume"].rolling(20, min_periods=10).mean(),
                "volchg": sd / r.rolling(90, min_periods=60).std(),
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "pos": np.arange(len(b)),
            })
            for h in H:
                fr = c.shift(-h) / c - 1
                f["fr%d" % h] = fr
                g = fr[(np.arange(len(b)) % h) == 0].dropna()
                allret[h] += list(g.values)
            rows.append(f)
        drift[coin] = {h: np.mean(allret[h]) for h in H}
    df = pd.concat(rows, ignore_index=True)
    for h in H:
        df["ex%d" % h] = df["fr%d" % h] - df["coin"].map(lambda k: drift[k][h])
    rc = df[df.rc]
    out = {}
    feats = ["width", "cloc", "ret1", "ret5", "ret20", "dhigh20", "volr", "volchg"]
    res = []
    for h in H:
        g = rc[(rc.pos % h) == 0]
        for ft in feats:
            s = g[[ft, "ex%d" % h, "day"]].dropna()
            s = s.replace([np.inf, -np.inf], np.nan).dropna()
            if len(s) < 30: continue
            x = s[ft].rank(pct=True) - 0.5
            y = s["ex%d" % h]
            X = np.column_stack([np.ones(len(x)), x.values])
            beta = np.linalg.lstsq(X, y.values, rcond=None)[0]
            e = y.values - X @ beta
            XtXi = np.linalg.inv(X.T @ X)
            meat = np.zeros((2, 2))
            for d, idx in s.groupby("day").indices.items():
                sc = (X[idx] * e[idx][:, None]).sum(0); meat += np.outer(sc, sc)
            G = s["day"].nunique()
            V = XtXi @ meat @ XtXi * G / (G - 1)
            q = pd.qcut(x, 5, labels=False, duplicates="drop")
            qm = y.groupby(q).mean()
            res.append({"h": h, "feat": ft, "n": len(s), "days": G, "slope_rank": beta[1], "t": beta[1] / np.sqrt(V[1, 1]),
                        "q1": qm.iloc[0], "q5": qm.iloc[-1]})
    out["rc_feature_slopes"] = pd.DataFrame(res)
    g = rc[(rc.pos % 5) == 0]
    out["rc_ex5_by_weekday"] = g.groupby("wd")["ex5"].agg(["mean", "count"])
    out["rc_ex15_mean_all"] = pd.Series({h: rc[(rc.pos % h) == 0]["ex%d" % h].mean() for h in H})
    # interaction: wide down day closing low
    g = rc[(rc.pos % 5) == 0].copy()
    g["wdl"] = g["width"] * (1 - g["cloc"]) * (g["ret1"] < 0)
    out["wide_down_low_q_ex5"] = g.groupby(pd.qcut(g["wdl"].rank(method="first"), 5, labels=False))["ex5"].agg(["mean", "count"])
    # book by window
    bk = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bk.append(d.assign(coin=coin, win=w))
    bd = pd.concat(bk)
    out["book_by_window"] = bd.groupby("win")["book_return"].agg(["mean", "count"])
    return out

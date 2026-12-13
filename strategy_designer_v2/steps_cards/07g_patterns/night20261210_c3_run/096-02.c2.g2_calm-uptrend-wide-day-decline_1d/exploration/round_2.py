def explore(data):
    import numpy as np, pandas as pd
    H = [5, 10, 15]
    rows = []; drift = {}
    for coin, wins in data["bars"].items():
        allret = {h: [] for h in H}
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float)
            r = c.pct_change(); sd = r.rolling(20, min_periods=15).std()
            f = pd.DataFrame({"coin": coin, "win": w,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "width": ((hi - lo) / c) / sd,
                "cloc": (c - lo) / (hi - lo).replace(0, np.nan),
                "ret1": r / sd,
                "dhigh20": (c / hi.rolling(20).max() - 1) / sd,
                "dhigh10": (c / hi.rolling(10).max() - 1) / sd,
                "dhigh40": (c / hi.rolling(40, min_periods=30).max() - 1) / sd,
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "pos": np.arange(len(b))})
            for h in H:
                fr = c.shift(-h) / c - 1; f["fr%d" % h] = fr
                allret[h] += list(fr[(np.arange(len(b)) % h) == 0].dropna().values)
            rows.append(f)
        drift[coin] = {h: np.mean(allret[h]) for h in H}
    df = pd.concat(rows, ignore_index=True)
    for h in H:
        df["ex%d" % h] = df["fr%d" % h] - df["coin"].map(lambda k: drift[k][h])
    rc = df[df.rc]
    def cl(s, ft, y):
        s = s[[ft, y, "day"]].replace([np.inf, -np.inf], np.nan).dropna()
        if len(s) < 25: return dict(n=len(s), slope=np.nan, t=np.nan)
        X = np.column_stack([np.ones(len(s)), s[ft].values]); yy = s[y].values
        beta = np.linalg.lstsq(X, yy, rcond=None)[0]; e = yy - X @ beta
        XtXi = np.linalg.inv(X.T @ X); meat = np.zeros((2, 2))
        for d, idx in s.groupby("day").indices.items():
            sc = (X[idx] * e[idx][:, None]).sum(0); meat += np.outer(sc, sc)
        G = s["day"].nunique(); V = XtXi @ meat @ XtXi * G / (G - 1)
        return dict(n=len(s), days=G, slope=beta[1], t=beta[1] / np.sqrt(V[1, 1]))
    out = {}
    res = []
    for h in H:
        g = rc[(rc.pos % h) == 0]
        for ft in ["dhigh10", "dhigh20", "dhigh40"]:
            res.append(dict(h=h, feat=ft, **cl(g, ft, "ex%d" % h)))
        gd = g[g.ret1 < 0].copy(); gd["shock"] = gd["width"] * (1 - gd["cloc"])
        res.append(dict(h=h, feat="downday_shock", **cl(gd, "shock", "ex%d" % h)))
        gd["drop"] = -gd["ret1"]
        res.append(dict(h=h, feat="downday_drop", **cl(gd, "drop", "ex%d" % h)))
    out["slopes_raw_units"] = pd.DataFrame(res)
    g = rc[(rc.pos % 10) == 0].copy()
    g["q"] = pd.qcut(g["dhigh20"].rank(method="first"), 5, labels=False)
    out["dhigh20_q_h10"] = g.groupby("q").agg(dh=("dhigh20", "mean"), total=("fr10", "mean"), ex=("ex10", "mean"),
                                              share_down=("fr10", lambda x: (x < 0).mean()), n=("fr10", "count"))
    lo = []
    for w in sorted(rc["win"].unique()):
        lo.append(dict(left_out=w, **cl(g[g.win != w], "dhigh20", "ex10")))
    out["lowo_dhigh20_h10"] = pd.DataFrame(lo)[["left_out", "n", "slope", "t"]]
    out["by_coin_h10"] = pd.DataFrame([dict(coin=k, **cl(g[g.coin == k], "dhigh20", "ex10")) for k in g.coin.unique()])
    out["by_year_h10"] = pd.DataFrame([dict(year=k, **cl(g[g.year == k], "dhigh20", "ex10")) for k in sorted(g.year.unique())])
    return out

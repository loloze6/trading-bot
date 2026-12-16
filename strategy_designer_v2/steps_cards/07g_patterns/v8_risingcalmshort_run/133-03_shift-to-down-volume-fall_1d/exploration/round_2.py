def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; v = b["volume"]; o = b["open"]
            n = len(b)
            b["pos"] = np.arange(n)
            r1 = c / c.shift(1) - 1
            b["r1p"] = r1
            b["f1"] = c.shift(-1) / c - 1
            b["f2"] = c.shift(-2) / c - 1
            b["f3"] = c.shift(-3) / c - 1
            dn = (r1 < 0).astype(float); up = (r1 > 0).astype(float)
            dv5 = (v * dn).rolling(5).sum(); tv5 = v.rolling(5).sum()
            dv20 = (v * dn).shift(5).rolling(20).sum(); tv20 = v.shift(5).rolling(20).sum()
            b["dshare5"] = dv5 / tv5
            b["shift"] = dv5 / tv5 - dv20 / tv20
            uv = (v * up); 
            b["upvol_ratio5"] = (uv.rolling(5).sum() / (v * dn).rolling(5).sum().replace(0, np.nan))
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["clv"] = (c - b["low"]) / rng
            b["vrel"] = v / v.rolling(20).mean()
            b["sd20"] = r1.rolling(20).std()
            b["z1"] = r1 / b["sd20"]
            b["zup_vol"] = b["z1"].clip(lower=0) * b["vrel"]
            b["upwick"] = (b["high"] - np.maximum(o, c)) / rng
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["alloc"] = b["postRebalance_current_allocation"]
            b["gain"] = b["alloc"] * b["f1"]
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    d1 = B.groupby("coin")["f1"].mean()
    d2 = B[B["pos"] % 2 == 0].groupby("coin")["f2"].mean()
    d3 = B[B["pos"] % 3 == 0].groupby("coin")["f3"].mean()
    B["x1"] = B["f1"] - B["coin"].map(d1)
    B["x2"] = B["f2"] - B["coin"].map(d2)
    B["x3"] = B["f3"] - B["coin"].map(d3)
    R = B[B["rc"]]
    grids = {"x1": R.dropna(subset=["x1"]), "x2": R[R["pos"] % 2 == 0].dropna(subset=["x2"]),
             "x3": R[R["pos"] % 3 == 0].dropna(subset=["x3"])}
    def tday(df, col):
        m = df[col].mean()
        dev = (df[col] - m).groupby(df["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(df)
        return m, (m / se if se > 0 else np.nan), len(df), df["day"].nunique()
    res = []
    for feat in ["shift", "dshare5", "upvol_ratio5", "z1", "zup_vol", "clv", "upwick", "vrel"]:
        for col, G in grids.items():
            g = G.dropna(subset=[feat])
            q = pd.qcut(g[feat].rank(method="first"), 5, labels=False)
            for k in range(5):
                m, t, nn, nd = tday(g[q == k], col)
                res.append({"feat": feat, "h": col, "q": k, "mean%": 100 * m, "t": t, "n": nn})
            # top minus bottom slope: corr t clustered
            x = (g[feat] - g[feat].mean()) / g[feat].std()
            y = g[col]
            beta = (x * y).sum() / (x * x).sum()
            e = (x * (y - y.mean() - beta * x)).groupby(g["day"]).sum()
            se = np.sqrt((e ** 2).sum()) / (x * x).sum()
            res.append({"feat": feat, "h": col, "q": "slope_t", "mean%": 100 * beta, "t": beta / se, "n": len(g)})
    res = pd.DataFrame(res)
    res["q"] = res["q"].astype(str)
    out["t by quintile + slope"] = res.pivot_table(index=["feat", "h"], columns="q", values="t").round(2)
    out["mean% by quintile + slope"] = res.pivot_table(index=["feat", "h"], columns="q", values="mean%").round(2)
    # weekday on 1-day excess in rc, by year half check: by window group
    R1 = grids["x1"].copy()
    R1["wgrp"] = np.where(R1["win"].str[1:].astype(int) <= 12, "w1-12", "w13-18")
    out["rc x1 by weekday x wgrp (mean%)"] = (R1.pivot_table(index="wd", columns="wgrp", values="x1", aggfunc="mean") * 100).round(3)
    wt = []
    for wd in range(7):
        m, t, nn, nd = tday(R1[R1["wd"] == wd], "x1")
        wt.append({"wd": wd, "mean%": 100 * m, "t": t, "n": nn})
    out["rc x1 by weekday t"] = pd.DataFrame(wt).round(3)
    # book: daily gain by quintile of shift, and gains around largest losses
    A = R[R["alloc"] < 0].dropna(subset=["gain"])
    out["book short bar gain by coin"] = A.groupby("coin")["gain"].agg(["mean", "count"]).round(5)
    # big up day in rc: z1 top decile next 1-3 day excess
    for col, G in grids.items():
        g = G.dropna(subset=["z1"])
        top = g[g["z1"] >= g["z1"].quantile(0.9)]
        m, t, nn, nd = tday(top, col)
        out[f"z1 top decile {col}"] = f"mean {100*m:.3f}% t {t:.2f} n {nn} days {nd}"
    return out

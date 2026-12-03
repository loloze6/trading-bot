def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c, o, hi, lo = b["close"], b["open"], b["high"], b["low"]
            rng = (hi - lo).replace(0, np.nan)
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b))})
            d["ret1"] = c / c.shift(1) - 1
            d["vol20"] = d["ret1"].rolling(20, min_periods=10).std()
            d["zret"] = d["ret1"] / d["vol20"]
            d["cloc"] = (c - lo) / rng
            d["openshare"] = (o - lo) / rng
            d["rngz"] = (hi - lo) / c / d["vol20"]
            d["dipz"] = (o - lo) / c / d["vol20"]
            d["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            d["yr"] = d["day"].dt.year
            for h in (1, 2, 3):
                d[f"f{h}"] = c.shift(-h) / c - 1
            d["reg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for h in (1, 2, 3):
        g = D[D["pos"] % h == 0]
        mu = g.groupby("coin")[f"f{h}"].mean()
        D.loc[g.index, f"x{h}"] = g[f"f{h}"] - g["coin"].map(mu)
    R = D[D["reg"]].copy()
    out = {}
    def mvclus(S, feats, y):
        s = S[feats + [y, "day"]].dropna()
        X = np.column_stack([np.ones(len(s)), s[feats].values]); Y = s[y].values
        XtXi = np.linalg.inv(X.T @ X); beta = XtXi @ X.T @ Y; e = Y - X @ beta
        G = pd.DataFrame(X * e[:, None]).groupby(s["day"].values).sum().values
        V = XtXi @ (G.T @ G) @ XtXi
        r = {"n": len(s), "days": s["day"].nunique()}
        for i, f in enumerate(feats):
            r[f"b_{f}%"] = beta[i + 1] * 100; r[f"t_{f}"] = beta[i + 1] / np.sqrt(V[i + 1, i + 1])
        return r
    tab = []
    for nm, S in (("all", R), ("up", R[R.ret1 > 0]), ("down", R[R.ret1 <= 0])):
        for h in (1, 2, 3):
            tab.append({"set": nm, "h": h, **mvclus(S, ["rngz", "cloc", "zret"], f"x{h}")})
    out["clustered multivar rngz cloc zret"] = pd.DataFrame(tab).round(3)
    q = pd.qcut(R["rngz"], 5, labels=False)
    out["rngz quintiles all days x1 x2 %"] = R.groupby(q).agg(rngz=("rngz", "mean"), x1=("x1", "mean"), x2=("x2", "mean"), n=("x1", "size")).assign(x1=lambda t: t.x1 * 100, x2=lambda t: t.x2 * 100).round(3)
    yy = []
    for y, S in R.groupby("yr"):
        r = mvclus(S, ["rngz"], "x1"); r2 = mvclus(S, ["rngz"], "x2") if S["x2"].notna().sum() > 20 else {}
        yy.append({"yr": y, "n": r["n"], "t1": r["t_rngz"], "t2": r2.get("t_rngz", np.nan)})
    out["rngz by year"] = pd.DataFrame(yy).round(2)
    cc = []
    for cn, S in R.groupby("coin"):
        if S["x1"].notna().sum() > 30:
            r = mvclus(S, ["rngz"], "x1"); cc.append({"coin": cn, "n": r["n"], "b%": r["b_rngz%"], "t": r["t_rngz"]})
    out["rngz by coin x1"] = pd.DataFrame(cc).round(2)
    up = R[R.ret1 > 0]
    tab = []
    for h in (1, 2, 3):
        tab.append({"h": h, **mvclus(up, ["dipz", "rngz"], f"x{h}")})
        tab.append({"h": h, **mvclus(up, ["openshare", "cloc"], f"x{h}")})
    out["up days dip vs range / close"] = pd.DataFrame(tab).round(3)
    return out

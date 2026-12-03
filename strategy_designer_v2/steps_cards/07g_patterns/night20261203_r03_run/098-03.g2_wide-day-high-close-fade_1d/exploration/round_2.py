def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            rng = (h - l)
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "near": 1 - (h - c) / rng.replace(0, np.nan),   # 1 = close at high
                "ret1z": r1 / sd30,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "pos": np.arange(len(b)),
            })
            for H in (1, 2, 3):
                df[f"f{H}"] = c.shift(-H) / c - 1
            rows.append(df)
    a = pd.concat(rows, ignore_index=True)

    def clus_t(s, x, y):
        s = s.dropna(subset=[x, y])
        X = s[x] - s[x].mean()
        b1 = (X * (s[y] - s[y].mean())).sum() / (X ** 2).sum()
        res = s[y] - s[y].mean() - b1 * X
        g = (X * res).groupby(s["day"]).sum()
        G = len(g)
        se = np.sqrt((g ** 2).sum() * G / (G - 1)) / (X ** 2).sum()
        return b1, b1 / se, G, len(s)

    def mean_t(s, y):
        d = s.groupby("day")[y].sum(); n = s.groupby("day")[y].count()
        m = s[y].mean()
        dev = (s[y] - m).groupby(s["day"]).sum()
        G = len(dev)
        se = np.sqrt((dev ** 2).sum() * G / (G - 1)) / len(s)
        return m, m / se, G

    tab = []
    for H in (1, 2, 3):
        for off in range(H):
            g = a[(a["pos"] % H) == off].copy()
            drift = a[a["pos"] % H == 0].groupby("coin")[f"f{H}"].mean()
            g["ex"] = g[f"f{H}"] - g["coin"].map(drift)
            g = g[g["rc"]].dropna(subset=["ex", "near"])
            b_all, t_all, G, n = clus_t(g, "near", "ex")
            up = g[g["near"] >= 0.5]
            b_up, t_up, Gu, nu = clus_t(up, "near", "ex")
            top = g[g["near"] >= 0.75]
            m_top, t_top, Gt = mean_t(top, "ex")
            low = g[g["near"] <= 0.25]
            m_low, t_low, Gl = mean_t(low, "ex")
            tab.append({"H": H, "grid_off": off, "n": n, "slope_all": b_all, "t_all": t_all,
                        "n_upperhalf": nu, "slope_upper": b_up, "t_upper": t_up,
                        "n_top25": len(top), "ex_top25": m_top, "t_top25": t_top,
                        "n_low25": len(low), "ex_low25": m_low, "t_low25": t_low})
    out["near-high slope and ends, rising calm"] = pd.DataFrame(tab).round(4)

    g = a[a["pos"] % 2 == 0].copy()
    drift = g.groupby("coin")["f2"].mean()
    g["ex"] = g["f2"] - g["coin"].map(drift)
    g = g[g["rc"]].dropna(subset=["ex", "near", "ret1z"])
    g["nearq"] = pd.qcut(g["near"], 4, labels=False)
    g["retpos"] = g["ret1z"] > 0
    out["H2 ex by near quartile x up day"] = g.pivot_table(index="nearq", columns="retpos", values="ex", aggfunc=["mean", "count"]).round(4)
    out["H2 top-half near: ex by year"] = g[g["near"] >= 0.5].groupby("year")["ex"].agg(["mean", "count"]).round(4)
    out["H2 top-half near: ex by coin"] = g[g["near"] >= 0.5].groupby("coin")["ex"].agg(["mean", "count"]).round(4)
    g["wnum"] = g["win"].str[1:].astype(int)
    g["half"] = np.where(g["wnum"] <= 12, "w1-12", "w13-18")
    rr = []
    for hv, s in g.groupby("half"):
        b1, t1, G, n = clus_t(s, "near", "ex")
        rr.append({"half": hv, "n": n, "slope": b1, "t": t1})
    out["H2 near slope by window half"] = pd.DataFrame(rr).round(4)
    # combined score among up days: near * ret1z
    up = g[g["ret1z"] > 0].copy()
    up["score"] = up["near"] * up["ret1z"]
    b1, t1, G, n = clus_t(up, "score", "ex")
    b2, t2, G2, n2 = clus_t(up, "near", "ex")
    b3, t3, G3, n3 = clus_t(up, "ret1z", "ex")
    out["H2 up days: slopes"] = pd.DataFrame([{"x": "near*ret1z", "n": n, "slope": b1, "t": t1},
                                              {"x": "near", "n": n2, "slope": b2, "t": t2},
                                              {"x": "ret1z", "n": n3, "slope": b3, "t": t3}]).round(4)
    # the book: position direction and daily returns by near of previous day
    return out
